"""File definitions from the Huawei inverter."""

import logging
import struct
import warnings
from calendar import monthrange
from collections.abc import Iterable, Iterator
from contextlib import suppress
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import Any, ClassVar

from huawei_solar.alarms import ActiveAlarm, AlarmLevel, HistoryAlarm
from huawei_solar.exceptions import DecodeError
from huawei_solar.modbus_pdu import PerformanceDataFrame
from huawei_solar.register_definitions.string import bytes_to_string
from huawei_solar.register_values import _IntEnumWithPrettyString

_LOGGER = logging.getLogger(__name__)

OPTIMIZER_ALARM_CODES = {
    0b0000_0000_0000_0001: "Input Overvoltage",
    0b0000_0000_0000_0010: "Input Undervoltage",
    0b0000_0000_0000_1000: "Output Overvoltage",
    0b0000_0000_0001_0000: "Overtemperature",
    0b0000_0000_0010_0000: "Output Short Circuit",
    0b0000_0000_0100_0000: "EEPROM Fault",
    0b0000_0000_1000_0000: "Internal Hardware Fault",
    0b0000_0001_0000_0000: "Abnormal Voltage To Ground",
    0b0000_0010_0000_0000: "Power-off due to heartbeat timeout",
    0b0000_0100_0000_0000: "Fast shutdown",
    0b0000_1000_0000_0000: "Request Escape Alarm",
    0b0001_0000_0000_0000: "Version mismatch alarm",
    0b1000_0000_0000_0000: "Input overvoltage",
    0b0001_0000_0000_0000_0000: "Overtemperature",
    0b0010_0000_0000_0000_0000: "Output short circuit",
    0b0100_0000_0000_0000_0000: "Internal hardware fault",
    0b1000_0000_0000_0000_0000: "Version mismatch alarm",
    0b0001_0000_0000_0000_0000_0000: "Backfeed alarm",
    0b0010_0000_0000_0000_0000_0000: "Abnormal output voltage",
    0b0100_0000_0000_0000_0000_0000: "Upgrade failure",
    0b0100_0000_0000_0000_0000_0000_0000: "Display bit 16 to bit 30 alarms",
}


class OptimizerRunningStatus(_IntEnumWithPrettyString):
    """Optimizer Running Status."""

    OFFLINE = 0
    STANDBY = 1
    FAULTY = 3
    RUNNING = 4
    POWER_OFF = 12


@dataclass(frozen=True, slots=True)
class OptimizerRealTimeData:
    """Optimizer History Real Time Data."""

    optimizer_address: int
    output_power: float  # W
    voltage_to_ground: float  # V
    alarm: list[str]
    output_voltage: float  # V
    output_current: float  # A
    input_voltage: float  # V
    input_current: float  # A
    temperature: float  # C
    running_status: OptimizerRunningStatus
    accumulated_energy_yield: float  # kWh


@dataclass(frozen=True, slots=True)
class OptimizerHistoryRealTimeDataUnit:
    """Optimizer History Real Time Data Unit."""

    time: datetime
    optimizers: list[OptimizerRealTimeData]


class OptimizerRealTimeDataFile:
    """Optimizer Real Time Data File."""

    FILE_TYPE = 0x44

    HEADER = "<4s8x"
    OPTIMIZER_DATA_UNIT = "<i4xhh"

    OPTIMIZER_DATA = "<3hI6hI"

    def __init__(self, file_data: bytes) -> None:
        """Create an OptimizerRealTimeDataFile from the byte-reprenstation."""
        self.data_units: list[OptimizerHistoryRealTimeDataUnit] = []

        offset = 0

        # Check if we have an empty file
        if len(file_data) < struct.calcsize(OptimizerRealTimeDataFile.HEADER):
            return

        try:
            self.file_version = struct.unpack_from(
                OptimizerRealTimeDataFile.HEADER,
                file_data,
                offset,
            )
            offset += struct.calcsize(OptimizerRealTimeDataFile.HEADER)

            has_next_optimizer_data_unit = True
            while has_next_optimizer_data_unit:
                (time, _length, number_of_optimizers) = struct.unpack_from(
                    OptimizerRealTimeDataFile.OPTIMIZER_DATA_UNIT,
                    file_data,
                    offset,
                )
                offset += struct.calcsize(OptimizerRealTimeDataFile.OPTIMIZER_DATA_UNIT)

                optimizers = []
                for _ in range(number_of_optimizers):
                    (
                        optimizer_address,
                        output_power,
                        voltage_to_ground,
                        alarm,
                        output_voltage,
                        output_current,
                        input_voltage,
                        input_current,
                        temperature,
                        running_status,
                        accumulated_energy_yield,
                    ) = struct.unpack_from(
                        OptimizerRealTimeDataFile.OPTIMIZER_DATA,
                        file_data,
                        offset,
                    )
                    offset += struct.calcsize(OptimizerRealTimeDataFile.OPTIMIZER_DATA)

                    alarms = []
                    for bit, value in OPTIMIZER_ALARM_CODES.items():
                        if alarm & bit:
                            alarms.append(value)

                    optimizers.append(
                        OptimizerRealTimeData(
                            optimizer_address,
                            output_power / 10,
                            voltage_to_ground / 10,
                            alarms,
                            output_voltage / 10,
                            output_current / 100,
                            input_voltage / 10,
                            input_current / 100,
                            temperature / 10,
                            OptimizerRunningStatus(running_status),
                            accumulated_energy_yield / 1000,
                        ),
                    )

                self.data_units.append(
                    OptimizerHistoryRealTimeDataUnit(
                        datetime.fromtimestamp(time, tz=UTC),
                        optimizers,
                    ),
                )

                has_next_optimizer_data_unit = offset < len(file_data)
        except struct.error as err:
            msg = "Could not decode optimizer real time data file: the contents is corrupted."
            raise DecodeError(msg) from err

    def __str__(self) -> str:
        """Return a string representation of a OptimizerHistoryDataFile."""
        return f"OptimizerHistoryDataFile(file_version=f{self.file_version}, data_units=f{self.data_units})"

    @staticmethod
    def query_within_timespan(start_time: int, end_time: int) -> bytes:
        """Create a query for values within a given timeframe."""
        # the values below were deduced from observing network traffic and reverse-engineering the app
        tag = 0x10
        value_length = 12

        reserved = 0
        return struct.pack(">BBIII", tag, value_length, start_time, end_time, reserved)


class OptimizerOnlineStatus(_IntEnumWithPrettyString):
    """Optimizer Online Status."""

    OFFLINE = 0
    ONLINE = 1
    DISCONNECTED = 2


@dataclass(frozen=True, slots=True)
class OptimizerSystemInformation:
    """Optimizer System Information."""

    optimizer_address: int
    online_status: OptimizerOnlineStatus
    string_number: int
    position_in_current_string: int | None  # relative position connection starting point
    sn: str
    software_version: str
    alias: str
    model: str

    # Following fields are available in V103:
    machine_id: int | None = None
    """16-bit Hardware Model Identifie"""
    one_to_more: bool | None = None
    """ indicates a 2:1 multi-module optimizer (such as MERC-1100/1300-P-AU)."""
    rated_power: int | None = None
    """Rated output capacity in Watts (e.g. 450, 600, 1100, 1300)."""
    cpu_type: int | None = None
    """Microcontroller/chip architecture type."""


INVALID_OPTIMIZER_POSITION = 0xFFFF


class OptimizerSystemInformationDataFile:
    """Optimizer System Information Data File."""

    FILE_TYPE = 0x45

    HEADER = ">4sHH?3xH"

    # first byte of string_number is ignored, as it seems that this is
    # always a duplicate of the second byte, resulting in string
    # numbers 257 and 514 instead of 1 and 2.
    # cfr: https://github.com/wlcrs/huawei_solar/issues/76#issue-1268597032
    V100_OPTIMIZER_FEATURE_DATA = ">HHxbH20s30s"
    V101_OPTIMIZER_FEATURE_DATA = ">HHxbH20s30s20s"
    V102_OPTIMIZER_FEATURE_DATA = ">HHxbH20s30s20s30s"
    V103_OPTIMIZER_FEATURE_DATA = ">HHxbH20s30s20s30sHHHH"

    def __init__(self, file_data: bytes) -> None:
        """Create Optimizer System Information Data File."""
        self.optimizers: list[OptimizerSystemInformation] = []

        try:
            offset = 0

            (
                self.file_version,
                _feature_data_sequence_number,
                _length,
                _reserved,
                number_of_optimizers,
            ) = struct.unpack_from(
                OptimizerSystemInformationDataFile.HEADER,
                file_data,
                offset,
            )
            offset += struct.calcsize(OptimizerSystemInformationDataFile.HEADER)

            if self.file_version == b"V100":
                for _ in range(number_of_optimizers):
                    (
                        optimizer_address,
                        online_status,
                        string_number,
                        position_in_current_string,
                        sn,
                        software_version,
                    ) = struct.unpack_from(
                        OptimizerSystemInformationDataFile.V100_OPTIMIZER_FEATURE_DATA,
                        file_data,
                        offset,
                    )
                    offset += struct.calcsize(
                        OptimizerSystemInformationDataFile.V100_OPTIMIZER_FEATURE_DATA,
                    )

                    self.optimizers.append(
                        OptimizerSystemInformation(
                            optimizer_address,
                            OptimizerOnlineStatus(online_status),
                            string_number,
                            (
                                position_in_current_string
                                if position_in_current_string != INVALID_OPTIMIZER_POSITION
                                else None
                            ),
                            bytes_to_string(sn),
                            bytes_to_string(software_version),
                            alias="",
                            model="NA",
                        ),
                    )

            elif self.file_version == b"V101":
                for _ in range(number_of_optimizers):
                    (
                        optimizer_address,
                        online_status,
                        string_number,
                        position_in_current_string,
                        sn,
                        software_version,
                        alias,
                    ) = struct.unpack_from(
                        OptimizerSystemInformationDataFile.V101_OPTIMIZER_FEATURE_DATA,
                        file_data,
                        offset,
                    )
                    offset += struct.calcsize(
                        OptimizerSystemInformationDataFile.V101_OPTIMIZER_FEATURE_DATA,
                    )

                    self.optimizers.append(
                        OptimizerSystemInformation(
                            optimizer_address,
                            OptimizerOnlineStatus(online_status),
                            string_number,
                            (
                                position_in_current_string
                                if position_in_current_string != INVALID_OPTIMIZER_POSITION
                                else None
                            ),
                            bytes_to_string(sn),
                            bytes_to_string(software_version),
                            bytes_to_string(alias),
                            model="NA",
                        ),
                    )

            elif self.file_version == b"V102":
                for _ in range(number_of_optimizers):
                    (
                        optimizer_address,
                        online_status,
                        string_number,
                        position_in_current_string,
                        sn,
                        software_version,
                        alias,
                        model,
                    ) = struct.unpack_from(
                        OptimizerSystemInformationDataFile.V102_OPTIMIZER_FEATURE_DATA,
                        file_data,
                        offset,
                    )
                    offset += struct.calcsize(
                        OptimizerSystemInformationDataFile.V102_OPTIMIZER_FEATURE_DATA,
                    )

                    self.optimizers.append(
                        OptimizerSystemInformation(
                            optimizer_address,
                            OptimizerOnlineStatus(online_status),
                            string_number,
                            (
                                position_in_current_string
                                if position_in_current_string != INVALID_OPTIMIZER_POSITION
                                else None
                            ),
                            bytes_to_string(sn),
                            bytes_to_string(software_version),
                            bytes_to_string(alias),
                            bytes_to_string(model),
                        ),
                    )

            elif self.file_version == b"V103":
                for _ in range(number_of_optimizers):
                    (
                        optimizer_address,
                        online_status,
                        string_number,
                        position_in_current_string,
                        sn,
                        software_version,
                        alias,
                        model,
                        machine_id,
                        one_to_more_raw,
                        rated_power,
                        cpu_type,
                    ) = struct.unpack_from(
                        OptimizerSystemInformationDataFile.V103_OPTIMIZER_FEATURE_DATA,
                        file_data,
                        offset,
                    )
                    offset += struct.calcsize(
                        OptimizerSystemInformationDataFile.V103_OPTIMIZER_FEATURE_DATA,
                    )

                    self.optimizers.append(
                        OptimizerSystemInformation(
                            optimizer_address,
                            OptimizerOnlineStatus(online_status),
                            string_number,
                            (
                                position_in_current_string
                                if position_in_current_string != INVALID_OPTIMIZER_POSITION
                                else None
                            ),
                            bytes_to_string(sn),
                            bytes_to_string(software_version),
                            bytes_to_string(alias),
                            bytes_to_string(model),
                            machine_id=machine_id,
                            one_to_more=(one_to_more_raw & 0xFF) == 2,  # noqa: PLR2004
                            rated_power=rated_power,
                            cpu_type=cpu_type,
                        ),
                    )
            else:
                msg = f"Unsupported OptimizerSystemInformation file version: {self.file_version}"
                raise DecodeError(
                    msg,
                )
        except struct.error as err:
            msg = "Could not decode optimizer system information data file: the contents is corrupted."
            raise DecodeError(msg) from err


# Alarm ids of the LUNA2000 battery rack controller (BCU): their reason field packs the reason id with the
# battery pack slot and the cabinet number.
_BCU_ALARM_IDS = range(3000, 4000)


@dataclass(frozen=True, slots=True)
class _AlarmReason:
    reason_id: int
    topn: bool
    location: bool
    slot: int | None
    cabinet: int | None


def _decode_reason(alarm_id: int, control_word: int, raw: bytes, *, hems_layout: bool) -> _AlarmReason:
    """Decode the 2-byte reason field of an alarm record like FusionSolar does.

    The reason field is not a little-endian u16 like the rest of the record. Normally the reason id is the
    second byte. Two flag bits in the control word mark a "TopN" alarm (reason in the first byte) or a "Location"
    alarm (a little-endian bitfield with the slot and cabinet). LUNA2000 BCU alarms that are not TopN use the
    same bitfield, big-endian.

    The flag bits are 11 (TopN) and 10 (Location) in history records and in records read through an EMMA
    (`hems_layout`), and 12 and 11 otherwise.
    """
    topn_bit, location_bit = (11, 10) if hems_layout else (12, 11)
    topn_flag = (control_word >> topn_bit) & 1
    location_flag = (control_word >> location_bit) & 1
    topn = topn_flag == 1 and location_flag == 0
    location = topn_flag == 1 and location_flag == 1

    if location:
        word = raw[0] | (raw[1] << 8)
    elif alarm_id in _BCU_ALARM_IDS and not topn:
        word = (raw[0] << 8) | raw[1]
    else:
        return _AlarmReason(raw[0] if topn else raw[1], topn=topn, location=False, slot=None, cabinet=None)

    return _AlarmReason(word & 0x3F, topn=topn, location=location, slot=(word >> 6) & 0x3F, cabinet=(word >> 12) & 0x0F)


class ActiveAlarmsDataFile:
    """Active Alarms Data File (File Type 0xA1 / 161).

    A bare array of 20-byte records without a header. Little-endian, except for the reason field (see
    `_decode_reason`).
    """

    FILE_TYPE = 0xA1
    # serial, equip id, alarm id, occur time, parameter (signed), control word, raw reason field
    RECORD_STRUCT = "<IHHIiH2s"
    TAG_MOUNTED_DEVICE = 0xE0
    MOUNT_MASTER_ADDRESS = 0xFF

    def __init__(self, file_data: bytes, *, hems_layout: bool = False) -> None:
        """Decode Active Alarms file.

        Set `hems_layout` when the file was read through an EMMA: the TopN/Location flags then sit one bit lower
        in the control word.
        """
        self.alarms: list[ActiveAlarm] = []

        try:
            for (
                serial_no,
                equip_id,
                alarm_id,
                occur_time,
                alarm_param,
                control_word,
                raw_reason,
            ) in _iter_alarm_records(ActiveAlarmsDataFile.RECORD_STRUCT, file_data, "active"):
                reason = _decode_reason(alarm_id, control_word, raw_reason, hems_layout=hems_layout)
                self.alarms.append(
                    ActiveAlarm(
                        serial_no=serial_no,
                        equip_id=equip_id,
                        alarm_id=alarm_id,
                        occur_time=datetime.fromtimestamp(occur_time, tz=UTC),
                        alarm_param=alarm_param,
                        control_word=control_word,
                        reason_id=reason.reason_id,
                        topn=reason.topn,
                        location=reason.location,
                        slot=reason.slot,
                        cabinet=reason.cabinet,
                        reason_raw=int.from_bytes(raw_reason),
                    )
                )
        except struct.error as err:
            msg = "Could not decode active alarms data file: the contents is corrupted."
            raise DecodeError(msg) from err

    @staticmethod
    def query_active_alarms(equip_id: int = 0) -> bytes:
        """Create the custom data to read the active alarms of a directly connected inverter or SDongle.

        FusionSolar sends tag 0x11, length 4, value 0 to the device's own unit. The value is not a device selector:
        `equip_id` is deprecated and ignored (FutureWarning).
        """
        if equip_id:
            warnings.warn(
                "The equip_id argument of query_active_alarms is ignored: the 0x11 query value is always 0.",
                FutureWarning,
                stacklevel=2,
            )
        return struct.pack(">BBI", 0x11, 4, 0)

    @staticmethod
    def query_mounted_active_alarms(logical_address: int | None = None) -> bytes:
        """Create the custom data to read active alarms through an EMMA (or SmartLogger) on its own unit.

        FusionSolar sends `E0 02 <address> 00`: the logical address (Modbus unit id) of the device behind the EMMA,
        or 0xFF for the EMMA itself (`logical_address` None or 0).
        """
        address = logical_address or ActiveAlarmsDataFile.MOUNT_MASTER_ADDRESS
        return bytes((ActiveAlarmsDataFile.TAG_MOUNTED_DEVICE, 2, address, 0))


def _iter_alarm_records(record_struct: str, file_data: bytes, kind: str) -> Iterator[tuple[Any, ...]]:
    """Unpack the fixed-size records of an alarm file, ignoring an incomplete trailing record."""
    record_size = struct.calcsize(record_struct)
    record_count, trailing = divmod(len(file_data), record_size)
    if trailing:
        _LOGGER.warning(
            "Ignoring %d trailing bytes in the %s alarms file: %s",
            trailing,
            kind,
            file_data[-trailing:].hex(" "),
        )
    for index in range(record_count):
        yield struct.unpack_from(record_struct, file_data, index * record_size)


class HistoryAlarmsDataFile:
    """History Alarms Data File (File Type 0xA2 / 162).

    A bare array of 24-byte records without a header. Little-endian, except for the reason field (see
    `_decode_reason`). FusionSolar always decodes the TopN/Location flags of history records in the EMMA layout.
    """

    FILE_TYPE = 0xA2
    # serial, equip id, alarm id, occur time, recover time, parameter (signed), control word, raw reason field
    RECORD_STRUCT = "<IHHIIiH2s"
    TAG_OCCUR_TIME = 0x20
    TAG_RECOVER_TIME = 0x21
    TAG_MOUNTED_RECOVER_TIME = 0x24

    def __init__(self, file_data: bytes) -> None:
        """Decode History Alarms file."""
        self.alarms: list[HistoryAlarm] = []

        try:
            for (
                serial_no,
                equip_id,
                alarm_id,
                occur_time,
                recover_time,
                alarm_param,
                control_word,
                raw_reason,
            ) in _iter_alarm_records(HistoryAlarmsDataFile.RECORD_STRUCT, file_data, "history"):
                reason = _decode_reason(alarm_id, control_word, raw_reason, hems_layout=True)
                self.alarms.append(
                    HistoryAlarm(
                        serial_no=serial_no,
                        equip_id=equip_id,
                        alarm_id=alarm_id,
                        occur_time=datetime.fromtimestamp(occur_time, tz=UTC),
                        recover_time=datetime.fromtimestamp(recover_time, tz=UTC),
                        alarm_param=alarm_param,
                        control_word=control_word,
                        reason_id=reason.reason_id,
                        topn=reason.topn,
                        location=reason.location,
                        slot=reason.slot,
                        cabinet=reason.cabinet,
                        reason_raw=int.from_bytes(raw_reason),
                    )
                )
        except struct.error as err:
            msg = "Could not decode history alarms data file: the contents is corrupted."
            raise DecodeError(msg) from err

    @staticmethod
    def query_within_timespan(
        start_time: int,
        end_time: int,
        tag: int = 0x24,
        *,
        big_endian_times: bool = False,
    ) -> bytes:
        """Create query custom data for history alarms file download within given timeframe.

        The times are device-local wall-clock epochs. Tag 0x24 is what FusionSolar sends to an EMMA or SmartLogger
        and to the devices behind it, tag 0x20 what it sends to a directly connected inverter or SDongle.

        Tag 0x24 carries little-endian times, except for a SmartLogger V5 (product model "Logger"), to which
        FusionSolar sends them big-endian (`big_endian_times`). The library does not detect a SmartLogger V5.
        """
        if tag == HistoryAlarmsDataFile.TAG_MOUNTED_RECOVER_TIME:
            # Tag 0x24 (36), Length 10, start_time uint32, end_time uint32, -1 (signed byte), order 0 (by recovery time)
            # Little-endian times, unlike the other tags, except for a SmartLogger V5.
            return struct.pack(">BBIIbb" if big_endian_times else "<BBIIbb", tag, 10, start_time, end_time, -1, 0)
        # Tag 0x20 / 0x21 (32 / 33), Length 9, start_time uint32, end_time uint32, -1 (signed byte)
        return struct.pack(">BBIIb", tag, 9, start_time, end_time, -1)


class PerformanceRequestType(_IntEnumWithPrettyString):
    """Inverter Performance & History Request Types."""

    HOUR_POWER = 0
    DAY_POWER = 1
    MONTH_POWER = 2
    YEAR_POWER = 3
    OUTPUT_POWER = 4
    INSULATION_RESISTANCE = 5
    BATTERY_CHARGE_AND_DISCHARGE_POWER = 6
    METER_POWER = 7
    BATTERY_CHARGE_DAY_POWER = 8
    BATTERY_DISCHARGE_DAY_POWER = 9
    ABSORB_HOUR_POWER = 10
    ABSORB_DAY_POWER = 11
    ABSORB_MONTH_POWER = 12
    ABSORB_YEAR_POWER = 13


@dataclass(frozen=True, slots=True)
class PerformanceDataPoint:
    """Historical telemetry data point."""

    time: datetime
    request_type: PerformanceRequestType | int
    value: float


class InverterPerformanceDataFile:
    """Decode Huawei Modbus 0x41/0x36 performance frames or their bare segment payloads.

    Each segment starts with a device timestamp and byte count, followed by signed
    32-bit samples. Monthly and yearly buckets advance by calendar months or years
    in UTC from the segment start, clamping the day to the end of shorter months.
    The cycle override applies to the fixed-interval request types.
    """

    _SEGMENT_HEADER = struct.Struct(">IB")
    _SAMPLE = struct.Struct(">i")

    # Gains corresponding to PerformanceRequestType
    GAINS: ClassVar[dict[PerformanceRequestType | int, int]] = {
        PerformanceRequestType.HOUR_POWER: 100,
        PerformanceRequestType.DAY_POWER: 100,
        PerformanceRequestType.MONTH_POWER: 100,
        PerformanceRequestType.YEAR_POWER: 100,
        PerformanceRequestType.OUTPUT_POWER: 1000,
        PerformanceRequestType.INSULATION_RESISTANCE: 1000,
        PerformanceRequestType.BATTERY_CHARGE_AND_DISCHARGE_POWER: 1000,
        PerformanceRequestType.METER_POWER: 1000,
        PerformanceRequestType.BATTERY_CHARGE_DAY_POWER: 100,
        PerformanceRequestType.BATTERY_DISCHARGE_DAY_POWER: 100,
        PerformanceRequestType.ABSORB_HOUR_POWER: 100,
        PerformanceRequestType.ABSORB_DAY_POWER: 100,
        PerformanceRequestType.ABSORB_MONTH_POWER: 100,
        PerformanceRequestType.ABSORB_YEAR_POWER: 100,
    }

    # App cycles in seconds. Insulation and daily battery energy default to daily
    # samples. Absorbed energy follows the corresponding generation interval.
    DEFAULT_CYCLES: ClassVar[dict[PerformanceRequestType | int, int]] = {
        PerformanceRequestType.HOUR_POWER: 3600,
        PerformanceRequestType.DAY_POWER: 86400,
        PerformanceRequestType.MONTH_POWER: 2678400,
        PerformanceRequestType.YEAR_POWER: 32140800,
        PerformanceRequestType.OUTPUT_POWER: 300,
        PerformanceRequestType.INSULATION_RESISTANCE: 86400,
        PerformanceRequestType.BATTERY_CHARGE_AND_DISCHARGE_POWER: 300,
        PerformanceRequestType.METER_POWER: 300,
        PerformanceRequestType.BATTERY_CHARGE_DAY_POWER: 86400,
        PerformanceRequestType.BATTERY_DISCHARGE_DAY_POWER: 86400,
        PerformanceRequestType.ABSORB_HOUR_POWER: 3600,
        PerformanceRequestType.ABSORB_DAY_POWER: 86400,
        PerformanceRequestType.ABSORB_MONTH_POWER: 2678400,
        PerformanceRequestType.ABSORB_YEAR_POWER: 32140800,
    }

    def __init__(
        self,
        file_data: bytes | Iterable[PerformanceDataFrame],
        request_type: PerformanceRequestType | int = PerformanceRequestType.HOUR_POWER,
        cycle: int | None = None,
    ) -> None:
        """Decode frames in order, validating each frame's segment count."""
        self.data_points: list[PerformanceDataPoint] = []
        self.request_type = request_type

        with suppress(ValueError):
            request_type = PerformanceRequestType(request_type)

        gain = self.GAINS.get(request_type, 100)
        validate_performance_data_cycle(cycle)
        # like before, a cycle of 0 (or None) means the default for the request type
        cycle_seconds = cycle or self.DEFAULT_CYCLES.get(request_type, 300)
        if isinstance(file_data, bytes):
            self._decode_segments(file_data, None, request_type, gain, cycle_seconds)
        else:
            for frame in file_data:
                if frame.request_type != request_type:
                    msg = (
                        f"Performance data frame has request type {int(frame.request_type)}, "
                        f"expected {int(request_type)}"
                    )
                    raise DecodeError(msg)
                self._decode_segments(frame.payload, frame.segment_count, request_type, gain, cycle_seconds)

    def _decode_segments(
        self,
        payload: bytes,
        segment_count: int | None,
        request_type: PerformanceRequestType | int,
        gain: int,
        cycle: int,
    ) -> None:
        offset = 0
        decoded_segments = 0
        while offset < len(payload):
            if len(payload) - offset < self._SEGMENT_HEADER.size:
                msg = "Incomplete performance data segment header"
                raise DecodeError(msg)
            start_time, nbytes = self._SEGMENT_HEADER.unpack_from(payload, offset)
            offset += self._SEGMENT_HEADER.size
            end_offset = offset + nbytes
            if end_offset > len(payload) or nbytes % self._SAMPLE.size:
                msg = f"Invalid performance data segment length: {nbytes} bytes with {len(payload) - offset} remaining"
                raise DecodeError(msg)

            start = datetime.fromtimestamp(start_time, tz=UTC)
            for index, (raw_value,) in enumerate(self._SAMPLE.iter_unpack(payload[offset:end_offset])):
                self.data_points.append(
                    PerformanceDataPoint(
                        time=self._point_time(start, index, request_type, cycle),
                        request_type=request_type,
                        value=raw_value / gain,
                    )
                )
            offset = end_offset
            decoded_segments += 1

        if segment_count is not None and decoded_segments != segment_count:
            msg = f"Performance data frame declares {segment_count} segments, found {decoded_segments}"
            raise DecodeError(msg)

    @staticmethod
    def _point_time(
        start: datetime,
        index: int,
        request_type: PerformanceRequestType | int,
        cycle: int,
    ) -> datetime:
        if request_type in (PerformanceRequestType.MONTH_POWER, PerformanceRequestType.ABSORB_MONTH_POWER):
            years, month_index = divmod(start.month - 1 + index, 12)
            year, month = start.year + years, month_index + 1
        elif request_type in (PerformanceRequestType.YEAR_POWER, PerformanceRequestType.ABSORB_YEAR_POWER):
            year, month = start.year + index, start.month
        else:
            return start + timedelta(seconds=index * cycle)

        return start.replace(year=year, month=month, day=min(start.day, monthrange(year, month)[1]))


def validate_performance_data_cycle(cycle: int | None) -> None:
    """Raise ValueError if an explicit performance data cycle is negative."""
    if cycle is not None and cycle < 0:
        msg = f"Performance data cycle must be non-negative, got {cycle}"
        raise ValueError(msg)


__all__ = [
    "INVALID_OPTIMIZER_POSITION",
    "OPTIMIZER_ALARM_CODES",
    "ActiveAlarm",
    "ActiveAlarmsDataFile",
    "AlarmLevel",
    "HistoryAlarm",
    "HistoryAlarmsDataFile",
    "InverterPerformanceDataFile",
    "OptimizerHistoryRealTimeDataUnit",
    "OptimizerOnlineStatus",
    "OptimizerRealTimeData",
    "OptimizerRealTimeDataFile",
    "OptimizerRunningStatus",
    "OptimizerSystemInformation",
    "OptimizerSystemInformationDataFile",
    "PerformanceDataPoint",
    "PerformanceRequestType",
    "validate_performance_data_cycle",
]
