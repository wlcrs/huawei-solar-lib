"""Tests for mounted-device topology, controller clock delegation, and device-epoch conversions."""

import struct
import time
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from typing import Any, cast
from unittest.mock import AsyncMock
from zoneinfo import ZoneInfo

import pytest
from huawei_solar.exceptions import ReadException
from huawei_solar.files import (
    ActiveAlarmsDataFile,
    HistoryAlarmsDataFile,
    PerformanceRequestType,
)
from huawei_solar.modbus_pdu import PerformanceDataFrame

from huawei_solar import AsyncHuaweiSolarClient
from huawei_solar import register_names as rn
from huawei_solar import register_values as rv
from huawei_solar.device import (
    EMMADevice,
    HuaweiSolarDevice,
    MeterDevice,
    SChargerDevice,
    SDongleDevice,
    SmartAcGunDevice,
    SmartGuardDevice,
    SmartLoadDevice,
    SmartLoggerDevice,
    SUN2000Device,
)
from huawei_solar.register_definitions import Result

_NOT_SUPPORTED = "not supported"


def _mock_client(unit_id: int = 1) -> AsyncMock:
    client = AsyncMock(spec=AsyncHuaweiSolarClient)
    client.unit_id = unit_id
    client.get.side_effect = ReadException(_NOT_SUPPORTED, modbus_exception_code=0x02)
    return client


def _make_emma(offset: timedelta | None = None) -> EMMADevice:
    device = EMMADevice(client=_mock_client(0), model_name="SmartHEMS")
    device._utc_offset = offset
    return device


def _make_smartlogger(
    *,
    time_zone: int | None = None,
    dst_state: int | None = None,
    dst_offset: int | None = None,
) -> SmartLoggerDevice:
    device = SmartLoggerDevice(client=_mock_client(0), model_name="SmartLogger")
    device._time_zone = time_zone
    device._dst_state = dst_state
    device._dst_offset = dst_offset
    return device


# ---------------------------------------------------------------------------
# 1. Topology: _parent_controller and _mount_master
# ---------------------------------------------------------------------------


def test_standalone_topology() -> None:
    sun = SUN2000Device(client=_mock_client(1), model_name="SUN2000")
    dongle = SDongleDevice(client=_mock_client(100), model_name="SDongleA-05")
    emma = _make_emma()
    smartlogger = _make_smartlogger()

    assert sun._parent_controller is None
    assert sun._mount_master is None
    assert dongle._parent_controller is None
    assert dongle._mount_master is None
    assert emma._parent_controller is None
    assert emma._mount_master is emma
    assert smartlogger._parent_controller is None
    assert smartlogger._mount_master is smartlogger


@pytest.mark.parametrize(
    "device_cls",
    [SUN2000Device, SmartGuardDevice, SChargerDevice, SmartAcGunDevice, SmartLoadDevice, MeterDevice],
)
def test_mounted_children_resolve_controller(device_cls: type[HuaweiSolarDevice]) -> None:
    emma = _make_emma()
    smartlogger = _make_smartlogger()

    under_emma = device_cls(client=_mock_client(3), model_name="child", primary_device=emma)
    under_sl = device_cls(client=_mock_client(4), model_name="child", primary_device=smartlogger)

    assert under_emma._parent_controller is emma
    assert under_emma._mount_master is emma
    assert under_sl._parent_controller is smartlogger
    assert under_sl._mount_master is smartlogger


def test_multi_hop_hierarchy_resolves_root_controller() -> None:
    emma = _make_emma()
    charger = SChargerDevice(client=_mock_client(6), model_name="FusionCharge", primary_device=emma)
    gun = SmartAcGunDevice(client=_mock_client(7), model_name="SmartAcGun", primary_device=charger)

    assert gun._parent_controller is emma
    assert gun._mount_master is emma


def test_non_mounted_subdevices_have_no_controller() -> None:
    master_inverter = SUN2000Device(client=_mock_client(1), model_name="SUN2000")
    cascaded_inverter = SUN2000Device(client=_mock_client(2), model_name="SUN2000", primary_device=master_inverter)

    dongle = SDongleDevice(client=_mock_client(100), model_name="SDongleA-05")
    inverter_via_dongle = SUN2000Device(client=_mock_client(1), model_name="SUN2000", primary_device=dongle)

    assert cascaded_inverter._parent_controller is None
    assert cascaded_inverter._mount_master is None
    assert inverter_via_dongle._parent_controller is None
    assert inverter_via_dongle._mount_master is None


def test_topology_cycle_guard() -> None:
    dev_a = SUN2000Device(client=_mock_client(1), model_name="SUN2000")
    dev_b = SUN2000Device(client=_mock_client(2), model_name="SUN2000", primary_device=dev_a)
    dev_a.primary_device = dev_b

    assert dev_a._parent_controller is None
    assert dev_b._mount_master is None


# ---------------------------------------------------------------------------
# 2. Authoritative clock delegation behind EMMA and SmartLogger
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("behind_emma", "emma_offset", "expected_hour"),
    [
        pytest.param(True, timedelta(hours=2), 10, id="emma-offset"),
        pytest.param(True, timedelta(0), 12, id="emma-utc"),
        pytest.param(True, None, 4, id="emma-fallback"),
        pytest.param(False, None, 4, id="direct"),
    ],
)
async def test_sun2000_behind_emma_clock_delegation(
    monkeypatch: pytest.MonkeyPatch,
    *,
    behind_emma: bool,
    emma_offset: timedelta | None,
    expected_hour: int,
) -> None:
    emma = _make_emma(offset=emma_offset)
    inverter = SUN2000Device(
        client=_mock_client(3),
        model_name="SUN2000",
        primary_device=emma if behind_emma else None,
    )
    inverter._time_zone = 480  # stale UTC+8 on inverter

    local_wall = datetime(2026, 11, 25, 12, 59, 57, tzinfo=UTC)
    local_epoch = int(local_wall.timestamp())
    expected_utc = datetime(2026, 11, 25, expected_hour, 59, 57, tzinfo=UTC)

    cast("AsyncMock", inverter.client.get).side_effect = None
    cast("AsyncMock", inverter.client.get).return_value = Result(local_wall, None)

    active_payload = struct.pack(ActiveAlarmsDataFile.RECORD_STRUCT, 1, 0, 2001, local_epoch, 0, 0, b"\x00\x01")
    history_payload = struct.pack(
        HistoryAlarmsDataFile.RECORD_STRUCT, 1, 0, 2001, local_epoch, local_epoch + 60, 0, 0, b"\x00\x01"
    )
    perf_payload = struct.pack(">IBi", local_epoch, 4, 150)

    async def mock_read_file(file_type: int, _customized_data: bytes | None = None) -> bytes:
        if file_type == ActiveAlarmsDataFile.FILE_TYPE:
            return active_payload
        return history_payload

    monkeypatch.setattr(inverter, "read_file", mock_read_file)
    monkeypatch.setattr(emma, "read_file", mock_read_file)
    cast("AsyncMock", inverter.client.get_performance_data_frames).return_value = [
        PerformanceDataFrame(0, PerformanceRequestType.HOUR_POWER, more=False, segment_count=1, payload=perf_payload)
    ]

    assert (await inverter.get(rn.STARTUP_TIME)).value == expected_utc
    (active_alarm,) = await inverter.get_active_alarms()
    assert active_alarm.occur_time == expected_utc
    (history_alarm,) = await inverter.get_history_alarms(0, 1)
    assert history_alarm.occur_time == expected_utc
    assert history_alarm.recover_time == expected_utc + timedelta(seconds=60)
    (perf_point,) = await inverter.get_performance_data(PerformanceRequestType.HOUR_POWER, 0, 1)
    assert perf_point.time == expected_utc


def test_sun2000_uses_emma_adopted_host_timezone(monkeypatch: pytest.MonkeyPatch) -> None:
    emma = _make_emma()
    emma._use_host_timezone = True
    inverter = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=emma)
    inverter._time_zone = 480

    local_wall = datetime(2026, 11, 25, 12, 59, 57, tzinfo=UTC)
    try:
        with monkeypatch.context() as host_tz:
            host_tz.setenv("TZ", "Europe/Bucharest")
            time.tzset()
            assert inverter._transform_datetime(local_wall) == datetime(2026, 11, 25, 10, 59, 57, tzinfo=UTC)
    finally:
        time.tzset()


@pytest.mark.parametrize(
    ("sl_tz", "sl_dst_state", "sl_dst_offset", "expected_hour"),
    [
        pytest.param(3600, 1, 60, 10, id="smartlogger-tz-and-dst"),
        pytest.param(0, 0, 0, 12, id="smartlogger-utc"),
        pytest.param(None, None, None, 4, id="smartlogger-fallback-to-inverter"),
    ],
)
async def test_sun2000_behind_smartlogger_clock_delegation(
    monkeypatch: pytest.MonkeyPatch,
    *,
    sl_tz: int | None,
    sl_dst_state: int | None,
    sl_dst_offset: int | None,
    expected_hour: int,
) -> None:
    smartlogger = _make_smartlogger(time_zone=sl_tz, dst_state=sl_dst_state, dst_offset=sl_dst_offset)
    inverter = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=smartlogger)
    inverter._time_zone = 480  # stale UTC+8

    local_wall = datetime(2026, 8, 21, 12, 0, 0, tzinfo=UTC)
    expected_utc = datetime(2026, 8, 21, expected_hour, 0, 0, tzinfo=UTC)

    cast("AsyncMock", inverter.client.get).side_effect = None
    cast("AsyncMock", inverter.client.get).return_value = Result(local_wall, None)
    active_payload = struct.pack(
        ActiveAlarmsDataFile.RECORD_STRUCT, 1, 0, 2001, int(local_wall.timestamp()), 0, 0, b"\x00\x01"
    )
    monkeypatch.setattr(smartlogger, "read_file", AsyncMock(return_value=active_payload))

    assert (await inverter.get(rn.STARTUP_TIME)).value == expected_utc
    (alarm,) = await inverter.get_active_alarms()
    assert alarm.occur_time == expected_utc


def test_sun2000_uses_smartlogger_adopted_host_timezone(monkeypatch: pytest.MonkeyPatch) -> None:
    smartlogger = _make_smartlogger()
    smartlogger._use_host_timezone = True
    inverter = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=smartlogger)
    inverter._time_zone = 480

    local_wall = datetime(2026, 8, 21, 12, 0, 0, tzinfo=UTC)
    try:
        with monkeypatch.context() as host_tz:
            host_tz.setenv("TZ", "Europe/Brussels")
            time.tzset()
            assert inverter._transform_datetime(local_wall) == datetime(2026, 8, 21, 10, 0, 0, tzinfo=UTC)
    finally:
        time.tzset()


@pytest.mark.parametrize(
    "device_cls",
    [SmartGuardDevice, SChargerDevice, SmartAcGunDevice, SmartLoadDevice, MeterDevice],
)
@pytest.mark.parametrize("controller_kind", ["emma", "smartlogger"])
async def test_clockless_mounted_devices_inherit_controller_timezone(
    monkeypatch: pytest.MonkeyPatch,
    device_cls: type[HuaweiSolarDevice],
    controller_kind: str,
) -> None:
    controller: HuaweiSolarDevice = (
        _make_emma(offset=timedelta(hours=2))
        if controller_kind == "emma"
        else _make_smartlogger(time_zone=3600, dst_state=1, dst_offset=60)
    )
    child = device_cls(client=_mock_client(6), model_name="child", primary_device=controller)

    true_utc = datetime(2026, 8, 21, 10, 0, 0, tzinfo=UTC)
    local_wall = datetime(2026, 8, 21, 12, 0, 0, tzinfo=UTC)
    local_epoch = int(local_wall.timestamp())

    assert child._transform_datetime(local_wall) == true_utc
    assert child._to_device_epoch(true_utc) == local_epoch

    active_payload = struct.pack(ActiveAlarmsDataFile.RECORD_STRUCT, 1, 0, 2001, local_epoch, 0, 0, b"\x00\x01")
    monkeypatch.setattr(child, "read_file", AsyncMock(return_value=active_payload))
    monkeypatch.setattr(controller, "read_file", AsyncMock(return_value=active_payload))
    (alarm,) = await child.get_active_alarms()
    assert alarm.occur_time == true_utc


# ---------------------------------------------------------------------------
# 3. _to_device_epoch conversions and file query windows
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("offset_minutes", "dst", "utc_dt", "expected_local"),
    [
        (120, False, datetime(2026, 11, 15, 1, 10, tzinfo=UTC), datetime(2026, 11, 15, 3, 10, tzinfo=UTC)),
        (120, True, datetime(2026, 8, 21, 10, 0, tzinfo=UTC), datetime(2026, 8, 21, 13, 0, tzinfo=UTC)),
        (-300, False, datetime(2026, 1, 15, 5, 0, tzinfo=UTC), datetime(2026, 1, 15, 0, 0, tzinfo=UTC)),
        (0, False, datetime(2026, 6, 1, 12, 0, tzinfo=UTC), datetime(2026, 6, 1, 12, 0, tzinfo=UTC)),
    ],
)
def test_to_device_epoch_with_fixed_offsets(
    offset_minutes: int,
    *,
    dst: bool,
    utc_dt: datetime,
    expected_local: datetime,
) -> None:
    sun = SUN2000Device(client=_mock_client(1), model_name="SUN2000")
    sun._time_zone = offset_minutes
    sun._dst = dst

    assert sun._to_device_epoch(utc_dt) == int(expected_local.timestamp())
    assert sun._to_device_epoch(1234567890) == 1234567890


def test_to_device_epoch_with_non_utc_and_naive_datetimes(monkeypatch: pytest.MonkeyPatch) -> None:
    emma = _make_emma(offset=timedelta(hours=2))
    bucharest = ZoneInfo("Europe/Bucharest")

    # 2026-11-15 03:10+02:00 is 01:10 UTC; wall clock in UTC+2 is 03:10 -> epoch of 2026-11-15 03:10 UTC
    aware_non_utc = datetime(2026, 11, 15, 3, 10, tzinfo=bucharest)
    expected_epoch = int(datetime(2026, 11, 15, 3, 10, tzinfo=UTC).timestamp())
    assert emma._to_device_epoch(aware_non_utc) == expected_epoch

    # Naive datetime is interpreted in the host's local timezone
    try:
        with monkeypatch.context() as host_tz:
            host_tz.setenv("TZ", "America/New_York")
            time.tzset()
            # 2026-11-15 00:00 EST (UTC-5) -> 05:00 UTC -> +2h EMMA = 07:00 local wall clock
            naive = datetime(2026, 11, 15, 0, 0)  # noqa: DTZ001
            assert emma._to_device_epoch(naive) == int(datetime(2026, 11, 15, 7, 0, tzinfo=UTC).timestamp())
    finally:
        time.tzset()


def test_to_device_epoch_with_adopted_host_timezone_across_dst(monkeypatch: pytest.MonkeyPatch) -> None:
    emma = _make_emma()
    emma._use_host_timezone = True
    try:
        with monkeypatch.context() as host_tz:
            host_tz.setenv("TZ", "Europe/Brussels")
            time.tzset()
            # Summer (+2h) and winter (+1h)
            summer_utc = datetime(2026, 8, 21, 10, 0, tzinfo=UTC)
            winter_utc = datetime(2026, 1, 15, 11, 0, tzinfo=UTC)
            assert emma._to_device_epoch(summer_utc) == int(datetime(2026, 8, 21, 12, 0, tzinfo=UTC).timestamp())
            assert emma._to_device_epoch(winter_utc) == int(datetime(2026, 1, 15, 12, 0, tzinfo=UTC).timestamp())
    finally:
        time.tzset()


async def test_history_and_performance_windows_use_controller_device_epochs(monkeypatch: pytest.MonkeyPatch) -> None:
    emma = _make_emma(offset=timedelta(hours=2))
    inverter = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=emma)
    inverter._time_zone = 480

    read_file = AsyncMock(return_value=b"")
    monkeypatch.setattr(inverter, "read_file", read_file)

    start_utc = datetime(2026, 11, 15, 8, 0, tzinfo=UTC)
    end_utc = datetime(2026, 11, 15, 10, 0, tzinfo=UTC)
    expected_start_epoch = int(datetime(2026, 11, 15, 10, 0, tzinfo=UTC).timestamp())
    expected_end_epoch = int(datetime(2026, 11, 15, 12, 0, tzinfo=UTC).timestamp())

    await inverter.get_history_alarms(start_utc, end_utc)
    read_file.assert_awaited_with(
        HistoryAlarmsDataFile.FILE_TYPE,
        HistoryAlarmsDataFile.query_within_timespan(expected_start_epoch, expected_end_epoch),
    )

    get_frames = AsyncMock(return_value=[])
    monkeypatch.setattr(inverter.client, "get_performance_data_frames", get_frames)
    await inverter.get_performance_data(PerformanceRequestType.HOUR_POWER, start_utc, end_utc)
    get_frames.assert_awaited_once_with(
        PerformanceRequestType.HOUR_POWER,
        expected_start_epoch,
        expected_end_epoch,
    )


# ---------------------------------------------------------------------------
# 4. Clock refresh (_refresh_clock / EMMADevice._refresh_utc_offset)
# ---------------------------------------------------------------------------


async def test_emma_offset_follows_dst_before_alarm_and_performance_reads(monkeypatch: pytest.MonkeyPatch) -> None:
    winter_wall = datetime(2026, 11, 15, 3, 10, tzinfo=UTC)
    true_utc = datetime(2026, 11, 15, 1, 10, tzinfo=UTC)
    winter_epoch = int(winter_wall.timestamp())

    emma = _make_emma(offset=timedelta(hours=3))  # stale summer offset
    child = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=emma)

    async def emma_get(name: rn.RegisterName) -> Result[Any]:
        assert emma.update_lock.locked()
        if name == rn.EMMA_LOCAL_TIME:
            return Result(winter_wall, None)
        if name == rn.EMMA_SYSTEM_TIME:
            return Result(true_utc, None)
        raise ReadException(name)

    cast("AsyncMock", emma.client.get).side_effect = emma_get

    active_payload = struct.pack(ActiveAlarmsDataFile.RECORD_STRUCT, 3, 0, 4006, winter_epoch, 0, 1, b"\x00\x02")
    perf_payload = struct.pack(">IBi", winter_epoch, 4, 250)
    monkeypatch.setattr(emma, "read_file", AsyncMock(return_value=active_payload))
    cast("AsyncMock", child.client.get_performance_data_frames).return_value = [
        PerformanceDataFrame(0, PerformanceRequestType.HOUR_POWER, more=False, segment_count=1, payload=perf_payload)
    ]

    (alarm,) = await emma.get_active_alarms()
    assert emma._utc_offset == timedelta(hours=2)
    assert alarm.occur_time == true_utc
    assert not emma.update_lock.locked()

    # Reset to stale summer offset and verify child's performance read refreshes EMMA's offset too
    emma._utc_offset = timedelta(hours=3)
    (point,) = await child.get_performance_data(PerformanceRequestType.HOUR_POWER, true_utc, true_utc)
    assert emma._utc_offset == timedelta(hours=2)
    assert point.time == true_utc
    assert not child.update_lock.locked()


@pytest.mark.parametrize("error", [ReadException("failed"), TimeoutError("timed out")])
async def test_emma_refresh_keeps_previous_offset_on_error(error: Exception) -> None:
    emma = _make_emma(offset=timedelta(hours=3))
    cast("AsyncMock", emma.client.get).side_effect = error

    await emma._refresh_clock()

    assert emma._utc_offset == timedelta(hours=3)
    assert not emma.update_lock.locked()


async def test_emma_without_initial_offset_recovers_on_refresh() -> None:
    emma = _make_emma(offset=None)
    local_wall = datetime(2026, 11, 15, 3, 10, tzinfo=UTC)
    true_utc = datetime(2026, 11, 15, 1, 10, tzinfo=UTC)

    async def emma_get(name: rn.RegisterName) -> Result[Any]:
        if name == rn.EMMA_LOCAL_TIME:
            return Result(local_wall, None)
        if name == rn.EMMA_SYSTEM_TIME:
            return Result(true_utc, None)
        raise ReadException(name)

    cast("AsyncMock", emma.client.get).side_effect = emma_get

    await emma._refresh_clock()

    assert emma._utc_offset == timedelta(hours=2)


# ---------------------------------------------------------------------------
# 5. SUN2000Device._get_system_time()
# ---------------------------------------------------------------------------


async def test_sun2000_get_system_time_behind_emma_uses_raw_emma_local_time() -> None:
    emma = _make_emma(offset=timedelta(hours=2))
    inverter = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=emma)

    raw_local_wall = datetime(2026, 11, 15, 14, 0, 0, tzinfo=UTC)

    async def emma_get(name: rn.RegisterName) -> Result[Any]:
        assert emma.update_lock.locked()
        if name == rn.EMMA_LOCAL_TIME:
            return Result(raw_local_wall, None)
        raise AssertionError(name)

    cast("AsyncMock", emma.client.get).side_effect = emma_get

    epoch = await inverter._get_system_time()

    # Must be the raw wall-clock epoch, NOT shifted by EMMA's _utc_offset
    assert epoch == int(raw_local_wall.timestamp())
    assert not emma.update_lock.locked()


async def test_sun2000_get_system_time_standalone_and_behind_smartlogger() -> None:
    standalone = SUN2000Device(client=_mock_client(1), model_name="SUN2000")
    cast("AsyncMock", standalone.client.get).side_effect = None
    cast("AsyncMock", standalone.client.get).return_value = Result(1700000000, "seconds")
    assert await standalone._get_system_time() == 1700000000

    smartlogger = _make_smartlogger(time_zone=3600)
    under_sl = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=smartlogger)
    cast("AsyncMock", under_sl.client.get).side_effect = None
    cast("AsyncMock", under_sl.client.get).return_value = Result(1700000123, "seconds")
    assert await under_sl._get_system_time() == 1700000123


# ---------------------------------------------------------------------------
# 6. SUN2000Device._populate_battery_feature_support()
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("parent_factory", "expected_capacity_control"),
    [
        (lambda: None, True),
        (lambda: SUN2000Device(client=_mock_client(10), model_name="SUN2000"), True),
        (lambda: SDongleDevice(client=_mock_client(100), model_name="SDongleA-05"), True),
        (_make_emma, False),
        (_make_smartlogger, False),
    ],
)
async def test_sun2000_battery_capacity_control_gated_by_mount_controller(
    parent_factory: Callable[[], HuaweiSolarDevice | None],
    *,
    expected_capacity_control: bool,
) -> None:
    parent = parent_factory()
    inverter = SUN2000Device(client=_mock_client(3), model_name="SUN2000", primary_device=parent)
    inverter.battery_1_type = rv.StorageProductModel.HUAWEI_LUNA2000

    async def inv_get(name: rn.RegisterName) -> Result[Any]:
        if name in (
            rn.FEATURE_MASK_2,
            rn.FEATURE_MASK_30306,
            rn.FEATURE_MASK_30283,
            rn.FEATURE_MASK_30342,
            rn.FEATURE_MASK_30343,
        ):
            return Result(0xFFFF_FFFF, None)
        raise ReadException(name)

    cast("AsyncMock", inverter.client.get).side_effect = inv_get

    feature_mask_3 = rv.FeatureMask3.CAPACITY_CONTROL | rv.FeatureMask3.SECONDARY_GRID_TIED_CHARGE_POWER_LIMIT
    await inverter._populate_battery_feature_support(feature_mask_3)

    assert inverter.supports_capacity_control is expected_capacity_control
    assert inverter.supports_dongle_charge_power_limit is expected_capacity_control
    assert inverter.supports_charge_from_grid_power is expected_capacity_control
    assert inverter.supports_discharge_power_adjustment is expected_capacity_control
    assert inverter.supports_recharge is expected_capacity_control
    assert inverter.supports_tou_discharge_to_grid_and_load is expected_capacity_control
