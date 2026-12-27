"""Library-level tests replaying real captured Modbus hardware traffic."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

from huawei_solar.modbus_client import AsyncHuaweiSolarClient

from huawei_solar import (
    EMMADevice,
    SUN2000Device,
    create_device_instance,
    create_sub_device_instance,
)
from huawei_solar import register_names as rn
from huawei_solar import register_values as rv

from .replay_transport import ReplayTransport

FIXTURES_DIR = Path(__file__).parent / "fixtures" / "modbus"
EXTRACTOR_PATH = Path(__file__).resolve().parents[2] / "scripts" / "extract_modbus_fixture.py"


async def test_replay_emma_and_sun2000_10k_lc0_issue_1382() -> None:
    """Replay EMMA-A02 + SUN2000-10K-LC0 init, batch read, and register write round-trip (#1382)."""
    transport = ReplayTransport.from_file(FIXTURES_DIR / "emma_sun2000_10k_lc0_issue_1382.json")
    client = AsyncHuaweiSolarClient(transport, unit_id=0)
    try:
        emma = await create_device_instance(client)
        assert isinstance(emma, EMMADevice)
        assert emma.model_name == "EMMA-A02"
        assert emma.serial_number == "TESTSN00"

        inverter = await create_sub_device_instance(emma, 3)
        assert isinstance(inverter, SUN2000Device)
        assert inverter.model_name == "SUN2000-10K-LC0"
        assert inverter.serial_number == "TESTSN03"
        # Meter register 37100 returns IllegalDataValue (0x03) behind EMMA
        assert inverter.power_meter_type is None
        assert inverter.battery_type == rv.StorageProductModel.HUAWEI_LUNA2000

        # Verify register write round-trip mutates replay memory and reads back cleanly
        await inverter.set(rn.STORAGE_MAXIMUM_CHARGING_POWER, 4000)
        assert any(uid == 3 for uid, _, _ in transport.writes)
        readback = await inverter.get(rn.STORAGE_MAXIMUM_CHARGING_POWER)
        assert readback.value == 4000
    finally:
        await client.disconnect()


async def test_replay_emma_and_sun2000_6ktl_l1_issue_1403() -> None:
    """Replay EMMA-A02 (battery_type=NONE) + SUN2000-6KTL-L1 + LUNA2000 (#1403)."""
    transport = ReplayTransport.from_file(FIXTURES_DIR / "emma_sun2000_6ktl_l1_issue_1403.json")
    client = AsyncHuaweiSolarClient(transport, unit_id=0)
    try:
        emma = await create_device_instance(client)
        assert isinstance(emma, EMMADevice)
        assert emma.model_name == "EMMA-A02"
        assert emma.battery_type == rv.StorageProductModel.NONE

        inverter = await create_sub_device_instance(emma, 3)
        assert isinstance(inverter, SUN2000Device)
        assert inverter.model_name == "SUN2000-6KTL-L1"
        assert inverter.battery_type == rv.StorageProductModel.HUAWEI_LUNA2000
        assert inverter.power_meter_type is None

        batch = await inverter.batch_update([rn.DEVICE_STATUS, rn.STORAGE_STATE_OF_CAPACITY])
        assert batch[rn.DEVICE_STATUS].value is not None
        assert batch[rn.STORAGE_STATE_OF_CAPACITY].value is not None
    finally:
        await client.disconnect()


async def test_replay_sun2000_8ktl_m1_with_22_optimizers_issue_1384() -> None:
    """Replay SUN2000-8KTL-M1 + three-phase meter + LUNA2000 + 22 optimizers (#1384)."""
    transport = ReplayTransport.from_file(FIXTURES_DIR / "sun2000_8ktl_m1_optimizers_issue_1384.json")
    client = AsyncHuaweiSolarClient(transport, unit_id=1)
    try:
        device = await create_device_instance(client)
        assert isinstance(device, SUN2000Device)
        assert device.model_name == "SUN2000-8KTL-M1"
        assert device.serial_number == "TESTSN01"
        assert device.power_meter_type == rv.MeterType.THREE_PHASE
        assert device.battery_type == rv.StorageProductModel.HUAWEI_LUNA2000
        assert device.has_optimizers == 22

        sys_info = await device.get_optimizer_system_information_data()
        assert len(sys_info) == 22
        assert sys_info[1].sn == "TESTOPT01001"
        assert sys_info[22].sn == "TESTOPT01022"

        history = await device.get_latest_optimizer_history_data()
        assert len(history) == 22
        assert all(opt.output_power >= 0.0 for opt in history.values())
    finally:
        await client.disconnect()


async def test_replay_sun2000_2ktl_l1_standalone_issue_1460() -> None:
    """Replay standalone single-phase SUN2000-2KTL-L1 without battery, meter, or optimizers (#1460)."""
    transport = ReplayTransport.from_file(FIXTURES_DIR / "sun2000_2ktl_l1_issue_1460.json")
    client = AsyncHuaweiSolarClient(transport, unit_id=1)
    try:
        device = await create_device_instance(client)
        assert isinstance(device, SUN2000Device)
        assert device.model_name == "SUN2000-2KTL-L1"
        assert device.battery_type == rv.StorageProductModel.NONE
        assert device.power_meter_type is None
        assert device.has_optimizers == 0

        status = await device.get(rn.DEVICE_STATUS)
        assert status.value is not None
    finally:
        await client.disconnect()


async def test_replay_sun2000_10ktl_m1_unit2_optimizers_issue_1238() -> None:
    """Replay device init and 21-optimizer 0x44/0x45 files on non-default unit_id=2 (#1238)."""
    transport = ReplayTransport.from_file(FIXTURES_DIR / "sun2000_10ktl_m1_unit2_optimizers_issue_1238.json")
    client = AsyncHuaweiSolarClient(transport, unit_id=2)
    try:
        device = await create_device_instance(client)
        assert isinstance(device, SUN2000Device)
        assert device.model_name == "SUN2000-10KTL-M1"
        assert device.client.unit_id == 2
        assert device.has_optimizers == 21

        sys_info = await device.get_optimizer_system_information_data()
        assert len(sys_info) == 21
        assert sys_info[1].sn == "TESTOPT02001"

        history = await device.get_latest_optimizer_history_data()
        assert len(history) == 21
    finally:
        await client.disconnect()


async def test_replay_dual_sun2000_10ktl_m1_cascade_issue_1303() -> None:
    """Replay dual-inverter cascade init and 18-optimizer 0x45 file on slave unit 2 (#1303)."""
    transport = ReplayTransport.from_file(FIXTURES_DIR / "dual_sun2000_10ktl_m1_cascade_issue_1303.json")
    client = AsyncHuaweiSolarClient(transport, unit_id=1)
    try:
        primary = await create_device_instance(client)
        assert isinstance(primary, SUN2000Device)
        assert primary.model_name == "SUN2000-10KTL-M1"
        assert primary.power_meter_type == rv.MeterType.THREE_PHASE
        assert primary.has_optimizers == 0

        secondary = await create_sub_device_instance(primary, 2)
        assert isinstance(secondary, SUN2000Device)
        assert secondary.model_name == "SUN2000-10KTL-M1"
        assert secondary.power_meter_type is None
        assert secondary.has_optimizers == 18

        sys_info = await secondary.get_optimizer_system_information_data()
        assert len(sys_info) == 18
        assert all(opt.model == "SUN2000-600W-P" for opt in sys_info.values())
    finally:
        await client.disconnect()


async def test_replay_emma_and_sun2000_6k_map0_with_11_optimizers_issue_1414() -> None:
    """Replay EMMA-A02 + SUN2000-6K-MAP0 + 11-optimizer 0x44/0x45 file transfers (#1414)."""
    transport = ReplayTransport.from_file(FIXTURES_DIR / "emma_sun2000_6k_map0_issue_1414.json")
    client = AsyncHuaweiSolarClient(transport, unit_id=0)
    try:
        emma = await create_device_instance(client)
        assert isinstance(emma, EMMADevice)
        assert emma.model_name == "EMMA-A02"

        inverter = await create_sub_device_instance(emma, 36)
        assert isinstance(inverter, SUN2000Device)
        assert inverter.model_name == "SUN2000-6K-MAP0"
        assert inverter.has_optimizers == 11

        sys_info = await inverter.get_optimizer_system_information_data()
        assert len(sys_info) == 11
        assert sys_info[1].sn == "TESTOPT36001"
        assert sys_info[11].sn == "TESTOPT36011"

        history = await inverter.get_latest_optimizer_history_data()
        assert len(history) == 11
        assert all(opt.output_power >= 0.0 for opt in history.values())
    finally:
        await client.disconnect()


def test_extract_modbus_fixture_strips_login_and_anonymizes_sn() -> None:
    """Verify the log extractor strips FC 0x41 login frames and anonymizes serial numbers."""
    spec = importlib.util.spec_from_file_location("extract_modbus_fixture", EXTRACTOR_PATH)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    # SN 'REAL123456' at register 30015 (0x753F), 10 regs
    sn_bytes = b"REAL123456".ljust(20, b"\x00").hex(" ")
    sample_log = [
        # FC03 read 30015 len=10 -> returns REAL123456
        "2026-12-01 10:00:00 DEBUG [tmodbus.raw_traffic] TCP sent: 00 01 00 00 00 06 01 03 75 3F 00 0A",
        f"2026-12-01 10:00:00 DEBUG [tmodbus.raw_traffic] TCP recv: 00 01 00 00 00 17 01 03 14 {sn_bytes}",
        # FC41 login challenge (sub-function 0x24) -> must be stripped
        "2026-12-01 10:00:01 DEBUG [tmodbus.raw_traffic] TCP sent: 00 02 00 00 00 04 01 41 24 00",
        "2026-12-01 10:00:01 DEBUG [tmodbus.raw_traffic] TCP recv: 00 02 00 00 00 06 01 41 24 02 aa bb",
        # FC03 read 37100 len=1 -> IllegalDataValue (0x03)
        "2026-12-01 10:00:02 DEBUG [tmodbus.raw_traffic] TCP sent: 00 03 00 00 00 06 01 03 90 EC 00 01",
        "2026-12-01 10:00:02 DEBUG [tmodbus.raw_traffic] TCP recv: 00 03 00 00 00 03 01 83 03",
    ]
    fixture = module.extract_fixture_from_lines(sample_log, source="unit test")

    unit1 = fixture["units"]["1"]
    decoded_sn = (
        b"".join(unit1["registers"][str(30015 + i)].to_bytes(2, "big") for i in range(10))
        .rstrip(b"\x00")
        .decode("ascii")
    )
    assert decoded_sn == "TESTSN01"
    assert "REAL123456" not in json.dumps(fixture)
    assert "pdus" not in unit1
    assert unit1["exceptions"] == {"37100:1": 3}
