"""Extract a sanitized Modbus replay fixture from a tmodbus raw traffic log.

Usage:
    uv run python scripts/extract_modbus_fixture.py <input.log> <output.json> [--source "issue #1382"]

Parses ``tmodbus.raw_traffic`` TCP/RTU sent/recv hex frames into a per-unit
sparse holding-register map, exception table, and special PDU lookup table
suitable for ``tests.huawei_solar.replay_transport.ReplayTransport``.

Sensitive registers (serial numbers, battery pack SNs, RegKeys, 4G APN
credentials, PV plant IDs) and optimizer serial numbers inside file 0x45 PDUs
are anonymized, and Huawei login frames (FC 0x41 sub-functions 0x24/0x25) are
stripped automatically.
"""

from __future__ import annotations

import argparse
import json
import re
import struct
from pathlib import Path
from typing import TYPE_CHECKING, Any

from tmodbus.utils.crc import calculate_crc16

from huawei_solar import modbus_pdu
from huawei_solar import register_names as rn
from huawei_solar.files import OptimizerSystemInformationDataFile
from huawei_solar.registers import REGISTERS

if TYPE_CHECKING:
    from collections.abc import Iterable

_RAW_TRAFFIC_RE = re.compile(r"tmodbus\.raw_traffic\]\s+(TCP|RTU)\s+(sent|recv):\s+([0-9a-fA-F ]+)")

_FC_READ_HOLDING_REGISTERS = 0x03
_FC_READ_HOLDING_REGISTERS_EXC = 0x83
_FC_WRITE_SINGLE_REGISTER = 0x06
_FC_WRITE_MULTIPLE_REGISTERS = 0x10
_FC_HUAWEI_PRIVATE = 0x41
_SUBFC_FILE_UPLOAD_FRAME = 0x06
_READ_HOLDING_REQUEST_LEN = 5
_MIN_EXCEPTION_RESPONSE_LEN = 2
_MIN_TCP_FRAME_LEN = 8
_MIN_RTU_FRAME_LEN = 4
_MIN_FILE_FRAME_RESP_LEN = 6
_MIN_FILE_START_RESP_LEN = 8
_COMPLETE_UPLOAD_RESP_LEN = 6
_OPTIMIZER_FRAME_REQ_HEX_LEN = 12

_LOGIN_SUBFUNCTIONS = frozenset(
    {
        modbus_pdu.LoginRequestChallengePDU.sub_function_code,
        modbus_pdu.LoginPDU.sub_function_code,
    },
)

# String registers containing PII / device identifiers to anonymize when present.
_SENSITIVE_STRING_REGISTERS: tuple[tuple[rn.RegisterName, str], ...] = (
    (rn.SERIAL_NUMBER, "TESTSN"),
    (rn.MONITORING_BOARD_SN, "TESTMBSN"),
    (rn.REGKEY, "TESTREGKEY"),
    (rn.PV_PLANT_ID, "TESTPLANT"),
    (rn.STORAGE_UNIT_1_SERIAL_NUMBER, "TESTBAT1SN"),
    (rn.STORAGE_UNIT_2_SERIAL_NUMBER, "TESTBAT2SN"),
    (rn.STORAGE_UNIT_1_BATTERY_PACK_1_SERIAL_NUMBER, "TESTP11SN"),
    (rn.STORAGE_UNIT_1_BATTERY_PACK_2_SERIAL_NUMBER, "TESTP12SN"),
    (rn.STORAGE_UNIT_1_BATTERY_PACK_3_SERIAL_NUMBER, "TESTP13SN"),
    (rn.STORAGE_UNIT_1_BATTERY_PACK_4_SERIAL_NUMBER, "TESTP14SN"),
    (rn.STORAGE_UNIT_2_BATTERY_PACK_1_SERIAL_NUMBER, "TESTP21SN"),
    (rn.STORAGE_UNIT_2_BATTERY_PACK_2_SERIAL_NUMBER, "TESTP22SN"),
    (rn.STORAGE_UNIT_2_BATTERY_PACK_3_SERIAL_NUMBER, "TESTP23SN"),
    (rn.SDONGLE_4G_APN, "test.apn"),
    (rn.SDONGLE_4G_DIAL_NUMBER, "*99#"),
    (rn.SDONGLE_4G_USER_NAME, "testuser"),
    (rn.SMARTLOGGER_EQUIPMENT_SERIAL_NUMBER_ESN, "TESTSLESN"),
    (rn.SMARTLOAD_SERIAL_NUMBER, "TESTSLODSN"),
)


def _encode_ascii_registers(text: str, length: int) -> list[int]:
    """Encode an ASCII string into big-endian u16 registers padded with NULs."""
    raw = text.encode("ascii")[: length * 2].ljust(length * 2, b"\x00")
    return [int.from_bytes(raw[i : i + 2], "big") for i in range(0, len(raw), 2)]


_OPTIMIZER_RECORD_SIZES: dict[bytes, int] = {
    b"V100": struct.calcsize(OptimizerSystemInformationDataFile.V100_OPTIMIZER_FEATURE_DATA),
    b"V101": struct.calcsize(OptimizerSystemInformationDataFile.V101_OPTIMIZER_FEATURE_DATA),
    b"V102": struct.calcsize(OptimizerSystemInformationDataFile.V102_OPTIMIZER_FEATURE_DATA),
    b"V103": struct.calcsize(OptimizerSystemInformationDataFile.V103_OPTIMIZER_FEATURE_DATA),
}
_OPTIMIZER_SN_OFFSET = struct.calcsize(">HHxbH")
_OPTIMIZER_SN_LEN = 20


def _recompute_optimizer_file_crc(pdus: dict[str, str], payload: bytearray) -> None:
    """Recompute the swapped CRC-16 in the CompleteUploadPDU response for file 0x45."""
    complete_key = "410c0145"
    if complete_key not in pdus:
        return
    file_len = len(payload)
    start_resp_hex = pdus.get("41050145")
    if start_resp_hex:
        start_resp = bytes.fromhex(start_resp_hex)
        if len(start_resp) >= _MIN_FILE_START_RESP_LEN:
            file_len = int.from_bytes(start_resp[4:8], "big")
    crc = calculate_crc16(bytes(payload[:file_len]))
    # get_file swaps bytes when comparing against CompleteUploadPDU's 2-byte CRC
    swapped = bytes([crc[1], crc[0]])
    complete_resp = bytes.fromhex(pdus[complete_key])
    if len(complete_resp) == _COMPLETE_UPLOAD_RESP_LEN:
        pdus[complete_key] = (complete_resp[:4] + swapped).hex()


def _collect_optimizer_file_chunks(
    pdus: dict[str, str],
) -> tuple[list[tuple[str, bytes, int]], bytearray] | None:
    """Reassemble file 0x45 upload frames in order."""
    frame_keys = sorted(
        (int(req[8:12], 16), req)
        for req in pdus
        if req.startswith("41060345") and len(req) == _OPTIMIZER_FRAME_REQ_HEX_LEN
    )
    if not frame_keys:
        return None

    chunks: list[tuple[str, bytes, int]] = []
    payload = bytearray()
    for _, req_hex in frame_keys:
        resp = bytes.fromhex(pdus[req_hex])
        if len(resp) < _MIN_FILE_FRAME_RESP_LEN or resp[0] != _FC_HUAWEI_PRIVATE or resp[1] != _SUBFC_FILE_UPLOAD_FRAME:
            return None
        chunk = resp[6:]
        chunks.append((req_hex, resp[:6], len(chunk)))
        payload.extend(chunk)
    return chunks, payload


def _sanitize_optimizer_system_info_pdus(unit_id: int, pdus: dict[str, str]) -> None:
    """Anonymize optimizer serial numbers inside file 0x45 PDUs and recompute CRC."""
    collected = _collect_optimizer_file_chunks(pdus)
    if collected is None:
        return
    chunks, payload = collected

    header_size = struct.calcsize(OptimizerSystemInformationDataFile.HEADER)
    if len(payload) < header_size:
        return
    file_version, _, _, _, num_optimizers = struct.unpack_from(OptimizerSystemInformationDataFile.HEADER, payload, 0)
    rec_size = _OPTIMIZER_RECORD_SIZES.get(file_version)
    if rec_size is None:
        return

    for idx in range(num_optimizers):
        sn_pos = header_size + idx * rec_size + _OPTIMIZER_SN_OFFSET
        if sn_pos + _OPTIMIZER_SN_LEN > len(payload):
            break
        fake_sn = f"TESTOPT{unit_id:02d}{idx + 1:03d}".encode("ascii").ljust(_OPTIMIZER_SN_LEN, b"\x00")
        payload[sn_pos : sn_pos + _OPTIMIZER_SN_LEN] = fake_sn

    cursor = 0
    for req_hex, prefix, chunk_len in chunks:
        pdus[req_hex] = (prefix + bytes(payload[cursor : cursor + chunk_len])).hex()
        cursor += chunk_len

    _recompute_optimizer_file_crc(pdus, payload)


def _sanitize_unit_registers(unit_id: int, registers: dict[int, int]) -> None:
    """Anonymize any sensitive string registers present in a unit's register map."""
    for reg_name, prefix in _SENSITIVE_STRING_REGISTERS:
        reg_def = REGISTERS.get(reg_name)
        if reg_def is None:
            continue
        start = reg_def.register
        length = reg_def.length
        if not any((start + offset) in registers for offset in range(length)):
            continue
        if all(registers.get(start + offset, 0) == 0 for offset in range(length)):
            continue
        replacement = _encode_ascii_registers(f"{prefix}{unit_id:02d}", length)
        for offset, val in enumerate(replacement):
            if (start + offset) in registers:
                registers[start + offset] = val


def _record_pdu_pair(
    unit_id: int,
    req_pdu: bytes,
    resp_pdu: bytes,
    registers_by_unit: dict[int, dict[int, int]],
    exceptions_by_unit: dict[int, dict[str, int]],
    pdus_by_unit: dict[int, dict[str, str]],
) -> None:
    """Record one matched request/response PDU pair into the per-unit tables."""
    if not req_pdu or not resp_pdu:
        return
    req_fc = req_pdu[0]
    resp_fc = resp_pdu[0]

    # Strip login / auth challenge frames (FC 0x41 sub-functions 0x24, 0x25)
    if (
        req_fc == _FC_HUAWEI_PRIVATE
        and len(req_pdu) >= _MIN_EXCEPTION_RESPONSE_LEN
        and req_pdu[1] in _LOGIN_SUBFUNCTIONS
    ):
        return

    # FC03: Read Holding Registers -> populate sparse register map or exception map
    if req_fc == _FC_READ_HOLDING_REGISTERS and len(req_pdu) == _READ_HOLDING_REQUEST_LEN:
        start = int.from_bytes(req_pdu[1:3], "big")
        count = int.from_bytes(req_pdu[3:5], "big")
        if resp_fc == _FC_READ_HOLDING_REGISTERS and len(resp_pdu) >= _MIN_EXCEPTION_RESPONSE_LEN + count * 2:
            unit_regs = registers_by_unit.setdefault(unit_id, {})
            for idx in range(count):
                addr = start + idx
                if addr not in unit_regs:
                    unit_regs[addr] = int.from_bytes(resp_pdu[2 + 2 * idx : 4 + 2 * idx], "big")
        elif resp_fc == _FC_READ_HOLDING_REGISTERS_EXC and len(resp_pdu) >= _MIN_EXCEPTION_RESPONSE_LEN:
            exceptions_by_unit.setdefault(unit_id, {})[f"{start}:{count}"] = resp_pdu[1]
        return

    # Skip write frames (FC06 / FC10) when building read-only initial memory image
    if req_fc in (_FC_WRITE_SINGLE_REGISTER, _FC_WRITE_MULTIPLE_REGISTERS):
        return

    # Store special PDUs (FC2B device discovery, FC41 file transfer, etc.)
    pdus_by_unit.setdefault(unit_id, {}).setdefault(req_pdu.hex(), resp_pdu.hex())


def _parse_traffic_line(line: str) -> tuple[str, str, bytes] | None:
    """Extract (protocol, direction, raw_bytes) from a tmodbus.raw_traffic log line."""
    match = _RAW_TRAFFIC_RE.search(line)
    if not match:
        return None
    proto, direction, hex_payload = match.groups()
    try:
        return proto, direction, bytes.fromhex(hex_payload)
    except ValueError:
        return None


def _iter_matched_pdu_pairs(lines: Iterable[str]) -> Iterable[tuple[int, bytes, bytes]]:
    """Yield matched (unit_id, request_pdu, response_pdu) tuples from traffic log lines."""
    pending_tcp: dict[int, tuple[int, bytes]] = {}
    pending_rtu: tuple[int, bytes] | None = None

    for line in lines:
        parsed = _parse_traffic_line(line)
        if parsed is None:
            continue
        proto, direction, raw = parsed

        if proto == "TCP" and len(raw) >= _MIN_TCP_FRAME_LEN:
            tid, uid, pdu = int.from_bytes(raw[0:2], "big"), raw[6], raw[7:]
            if direction == "sent":
                pending_tcp[tid] = (uid, pdu)
            elif direction == "recv" and tid in pending_tcp:
                req_uid, req_pdu = pending_tcp.pop(tid)
                yield req_uid, req_pdu, pdu
        elif proto == "RTU" and len(raw) >= _MIN_RTU_FRAME_LEN:
            uid, pdu = raw[0], raw[1:-2]
            if direction == "sent":
                pending_rtu = (uid, pdu)
            elif direction == "recv" and pending_rtu is not None:
                req_uid, req_pdu = pending_rtu
                pending_rtu = None
                if uid == req_uid:
                    yield req_uid, req_pdu, pdu


def extract_fixture_from_lines(
    lines: Iterable[str],
    *,
    source: str = "",
) -> dict[str, Any]:
    """Parse tmodbus.raw_traffic lines into a sanitized replay fixture dict."""
    registers_by_unit: dict[int, dict[int, int]] = {}
    exceptions_by_unit: dict[int, dict[str, int]] = {}
    pdus_by_unit: dict[int, dict[str, str]] = {}

    for unit_id, req_pdu, resp_pdu in _iter_matched_pdu_pairs(lines):
        _record_pdu_pair(unit_id, req_pdu, resp_pdu, registers_by_unit, exceptions_by_unit, pdus_by_unit)

    all_units = sorted(set(registers_by_unit) | set(exceptions_by_unit) | set(pdus_by_unit))
    units_output: dict[str, Any] = {}
    for uid in all_units:
        unit_regs = registers_by_unit.get(uid, {})
        _sanitize_unit_registers(uid, unit_regs)
        unit_data: dict[str, Any] = {
            "registers": {str(addr): unit_regs[addr] for addr in sorted(unit_regs)},
        }
        if exceptions_by_unit.get(uid):
            unit_data["exceptions"] = dict(sorted(exceptions_by_unit[uid].items()))
        if pdus_by_unit.get(uid):
            _sanitize_optimizer_system_info_pdus(uid, pdus_by_unit[uid])
            unit_data["pdus"] = dict(sorted(pdus_by_unit[uid].items()))
        units_output[str(uid)] = unit_data

    return {
        "source": source,
        "units": units_output,
    }


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Path to tmodbus debug log")
    parser.add_argument("output", type=Path, help="Path to output JSON fixture")
    parser.add_argument("--source", default="", help="Optional provenance note")
    args = parser.parse_args()

    fixture = extract_fixture_from_lines(
        args.input.read_text(encoding="utf-8", errors="replace").splitlines(),
        source=args.source,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(fixture, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
