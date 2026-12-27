"""In-memory Modbus replay transport backed by captured tmodbus traffic fixtures."""

from __future__ import annotations

import json
from typing import TYPE_CHECKING, Any

from tmodbus.exceptions import (
    IllegalDataAddressError,
    IllegalFunctionError,
    error_code_to_exception_map,
)
from tmodbus.transport.async_base import AsyncBaseTransport

if TYPE_CHECKING:
    from pathlib import Path

    from tmodbus.pdu.base import RT, BaseClientPDU


class ReplayTransport(AsyncBaseTransport):
    """AsyncBaseTransport serving real captured register maps and special PDUs."""

    def __init__(self, fixture_data: dict[str, Any]) -> None:
        """Initialize replay state from parsed fixture JSON."""
        self._open = False
        self._units: dict[int, dict[str, Any]] = {}
        self.writes: list[tuple[int, int, list[int]]] = []

        for unit_str, unit_data in fixture_data.get("units", {}).items():
            uid = int(unit_str)
            self._units[uid] = {
                "registers": {int(addr): int(val) for addr, val in unit_data.get("registers", {}).items()},
                "exceptions": {
                    tuple(int(part) for part in key.split(":")): int(code)
                    for key, code in unit_data.get("exceptions", {}).items()
                },
                "pdus": dict(unit_data.get("pdus", {})),
            }

    @classmethod
    def from_file(cls, path: Path) -> ReplayTransport:
        """Load a ReplayTransport from a JSON fixture file."""
        return cls(json.loads(path.read_text(encoding="utf-8")))

    def seed_registers(self, unit_id: int, start_address: int, values: list[int]) -> None:
        """Seed holding registers for a unit without overwriting captured values."""
        unit_regs: dict[int, int] = self._units.setdefault(
            unit_id,
            {"registers": {}, "exceptions": {}, "pdus": {}},
        )["registers"]
        for offset, value in enumerate(values):
            unit_regs.setdefault(start_address + offset, value)

    async def open(self) -> None:
        """Open the replay transport."""
        self._open = True

    async def close(self) -> None:
        """Close the replay transport."""
        self._open = False

    def is_open(self) -> bool:
        """Return whether the transport is open."""
        return self._open

    def _raise_modbus_error(self, function_code: int, error_code: int) -> None:
        exc_cls = error_code_to_exception_map.get(error_code)
        if exc_cls is not None:
            raise exc_cls(function_code)
        raise IllegalDataAddressError(function_code)

    def _lookup_pdu(self, pdus: dict[str, str], req_bytes: bytes) -> bytes | None:
        req_hex = req_bytes.hex()
        if req_hex in pdus:
            return bytes.fromhex(pdus[req_hex])

        # StartFileUpload (FC 0x41, sub-function 0x05) embeds wall-clock timestamps
        # for history/optimizer files (e.g. file_type 0x44); fall back to file_type match.
        if len(req_bytes) >= 4 and req_bytes[0] == 0x41 and req_bytes[1] == 0x05:
            file_type = req_bytes[3]
            for recorded_req_hex, recorded_resp_hex in pdus.items():
                recorded_req = bytes.fromhex(recorded_req_hex)
                if (
                    len(recorded_req) >= 4
                    and recorded_req[0] == 0x41
                    and recorded_req[1] == 0x05
                    and recorded_req[3] == file_type
                ):
                    return bytes.fromhex(recorded_resp_hex)

        return None

    def _handle_read_holding(self, unit_state: dict[str, Any], req_bytes: bytes) -> bytes:
        start = int.from_bytes(req_bytes[1:3], "big")
        count = int.from_bytes(req_bytes[3:5], "big")
        exceptions: dict[tuple[int, int], int] = unit_state["exceptions"]
        if (start, count) in exceptions:
            self._raise_modbus_error(0x03, exceptions[(start, count)])
        for (exc_start, exc_count), exc_code in exceptions.items():
            if exc_start < start + count and start < exc_start + exc_count:
                self._raise_modbus_error(0x03, exc_code)

        registers: dict[int, int] = unit_state["registers"]
        if all((start + offset) in registers for offset in range(count)):
            payload = b"".join(registers[start + offset].to_bytes(2, "big") for offset in range(count))
            return bytes([0x03, len(payload)]) + payload
        raise IllegalDataAddressError(0x03)

    def _handle_write_single(self, unit_id: int, unit_state: dict[str, Any], req_bytes: bytes) -> bytes:
        addr = int.from_bytes(req_bytes[1:3], "big")
        val = int.from_bytes(req_bytes[3:5], "big")
        unit_state["registers"][addr] = val
        self.writes.append((unit_id, addr, [val]))
        return req_bytes

    def _handle_write_multiple(self, unit_id: int, unit_state: dict[str, Any], req_bytes: bytes) -> bytes:
        start = int.from_bytes(req_bytes[1:3], "big")
        count = int.from_bytes(req_bytes[3:5], "big")
        data = req_bytes[6:]
        values = [int.from_bytes(data[2 * i : 2 * i + 2], "big") for i in range(count)]
        for offset, val in enumerate(values):
            unit_state["registers"][start + offset] = val
        self.writes.append((unit_id, start, values))
        return req_bytes[:5]

    async def send_and_receive(self, unit_id: int, pdu: BaseClientPDU[RT]) -> RT:
        """Serve a Modbus PDU from captured registers/PDUs or apply writes in memory."""
        req_bytes = pdu.encode_request()
        fc = req_bytes[0]

        unit_state = self._units.get(unit_id)
        if unit_state is None:
            msg = f"Unit {unit_id} not present in replay fixture"
            raise TimeoutError(msg)

        if fc == 0x03 and len(req_bytes) == 5:
            return pdu.decode_response(self._handle_read_holding(unit_state, req_bytes))
        if fc == 0x06 and len(req_bytes) == 5:
            return pdu.decode_response(self._handle_write_single(unit_id, unit_state, req_bytes))
        if fc == 0x10 and len(req_bytes) >= 6:
            return pdu.decode_response(self._handle_write_multiple(unit_id, unit_state, req_bytes))

        resp_bytes = self._lookup_pdu(unit_state["pdus"], req_bytes)
        if resp_bytes is None:
            raise IllegalFunctionError(fc)
        if resp_bytes[0] == (fc | 0x80) and len(resp_bytes) >= 2:
            self._raise_modbus_error(fc, resp_bytes[1])
        return pdu.decode_response(resp_bytes)
