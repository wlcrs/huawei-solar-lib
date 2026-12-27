"""Higher-level access to Huawei Solar inverters."""

import logging
from contextlib import suppress
from datetime import UTC, datetime, timedelta
from functools import cached_property
from typing import Any

from huawei_solar import register_names as rn
from huawei_solar import register_values as rv
from huawei_solar.exceptions import (
    HuaweiSolarException,
    ReadException,
)
from huawei_solar.files import (
    OptimizerRealTimeData,
    OptimizerRealTimeDataFile,
    OptimizerSystemInformation,
    OptimizerSystemInformationDataFile,
)
from huawei_solar.register_definitions import Result, TimestampRegister
from huawei_solar.registers import METER_REGISTERS, REGISTERS

from .base import HuaweiSolarDeviceWithLogin
from .emma import EMMADevice

_LOGGER = logging.getLogger(__name__)

_PARAMETER_LOCK_REGISTER_FLAGS: dict[rn.RegisterName, rv.ParameterLockFlags] = {
    rn.ACTIVE_POWER_PERCENTAGE_DERATING: rv.ParameterLockFlags.ACTIVE_POWER_PERCENTAGE_DERATING,
    rn.ACTIVE_POWER_FIXED_VALUE_DERATING: rv.ParameterLockFlags.ACTIVE_POWER_FIXED_VALUE_DERATING,
    rn.REACTIVE_POWER_COMPENSATION: rv.ParameterLockFlags.REACTIVE_POWER_COMPENSATION,
    rn.POWER_FACTOR_2: rv.ParameterLockFlags.POWER_FACTOR,
    rn.STORAGE_CHARGE_FROM_GRID_FUNCTION: rv.ParameterLockFlags.CHARGE_FROM_GRID,
    rn.STORAGE_POWER_OF_CHARGE_FROM_GRID: rv.ParameterLockFlags.GRID_CHARGE_MAXIMUM_POWER,
    rn.STORAGE_GRID_CHARGE_CUTOFF_STATE_OF_CHARGE: rv.ParameterLockFlags.GRID_CHARGE_CUTOFF_SOC,
    rn.STORAGE_CHARGING_CUTOFF_CAPACITY: rv.ParameterLockFlags.END_OF_CHARGE_SOC,
    rn.STORAGE_DISCHARGING_CUTOFF_CAPACITY: rv.ParameterLockFlags.END_OF_DISCHARGE_SOC,
}

MAX_NUMBER_OF_PV_STRINGS = 24

_FEATURE_MASK_BATCH_1: list[rn.RegisterName] = [
    rn.FEATURE_MASK_2,
    rn.FEATURE_MASK_3,
]

_FEATURE_MASK_BATCH_2: list[rn.RegisterName] = [
    rn.FEATURE_MASK_30283,
    rn.PARAMETER_LOCK_FLAGS,
    rn.FEATURE_MASK_30306,
    rn.FEATURE_MASK_30308,
    rn.FEATURE_MASK_30309,
    rn.FEATURE_MASK_30310,
    rn.FEATURE_MASK_30316,
    rn.FEATURE_MASK_30320,
    rn.FEATURE_MASK_30341,
    rn.FEATURE_MASK_30342,
    rn.FEATURE_MASK_30343,
]


class SUN2000Device(HuaweiSolarDeviceWithLogin):
    """A Huawei SUN2000 device."""

    serial_number: str
    product_number: str
    firmware_version: str
    software_version: str

    pv_string_count: int = 0
    has_optimizers: bool = False

    battery_1_type: rv.StorageProductModel = rv.StorageProductModel.NONE
    battery_2_type: rv.StorageProductModel = rv.StorageProductModel.NONE
    power_meter_online = False
    power_meter_type: rv.MeterType | None = None

    _pv_registers: list[str]
    _ess_low_power_readable: bool = False

    _time_zone: int | None = None
    _dst: bool | None = None

    _previous_device_status: str | None = None

    @classmethod
    def supports_device(cls, model_name: str) -> bool:
        """Check if this class support the given device."""
        return model_name.startswith(
            (
                "SUN",
                "EDF ESS",
                "Powershifter",
                "SWI300",
            ),
        )

    async def _populate_additional_fields(self) -> None:
        (
            serial_number_result,
            pn_result,
            firmware_version_result,
            software_version_result,
        ) = await self.client.get_multiple(
            [
                rn.SERIAL_NUMBER,
                rn.PN,
                rn.FIRMWARE_VERSION,
                rn.SOFTWARE_VERSION,
            ],
        )
        self.serial_number = serial_number_result.value
        self.product_number = pn_result.value
        self.firmware_version = firmware_version_result.value
        self.software_version = software_version_result.value

        self.pv_string_count = (await self.client.get(rn.NB_PV_STRINGS)).value
        self._pv_registers = _compute_pv_registers(self.pv_string_count)

        # some inverters throw an IllegalAddress exception when accessing this address
        with suppress(ReadException):
            self.has_optimizers = (await self.client.get(rn.NB_OPTIMIZERS)).value

        with suppress(ReadException):
            self.battery_1_type = (await self.client.get(rn.STORAGE_UNIT_1_PRODUCT_MODEL)).value

        with suppress(ReadException):
            self.battery_2_type = (await self.client.get(rn.STORAGE_UNIT_2_PRODUCT_MODEL)).value

        if (
            self.battery_1_type is not rv.StorageProductModel.NONE
            and self.battery_2_type is not rv.StorageProductModel.NONE
            and self.battery_1_type != self.battery_2_type
        ):
            _LOGGER.warning(
                "Detected two batteries of a different type. This can lead to unexpected behavior",
            )

        await self._populate_feature_support()

    async def _populate_feature_support(self) -> None:
        """Check feature masks to determine supported hardware and firmware capabilities."""
        self._feature_masks: dict[rn.RegisterName, int | None] = {
            **await self._read_feature_mask_batch(_FEATURE_MASK_BATCH_1),
            **await self._read_feature_mask_batch(_FEATURE_MASK_BATCH_2),
        }

        # Some setups advertise 30342 bit 4 yet reject 47842 reads (e.g. IllegalDataValueError).
        if self.battery_type != rv.StorageProductModel.NONE and self._has_mask_bit(
            rn.FEATURE_MASK_30342, rv.FeatureMask30342.ESS_LOW_POWER
        ):
            self._ess_low_power_readable = await self._is_register_readable(rn.STORAGE_ESS_LOW_POWER)
        else:
            self._ess_low_power_readable = False

        with suppress(ReadException):
            self.power_meter_online = (await self.client.get(rn.METER_STATUS)).value == rv.MeterStatus.NORMAL

        # Caveat: if the inverter is in offline mode, and the power meter is thus offline,
        # we will incorrectly detect that no power meter is present.
        if self.power_meter_online:
            self.power_meter_type = (await self.client.get(rn.METER_TYPE)).value

        # reading these registers fails on some firmware versions (cfr. https://github.com/wlcrs/huawei_solar/issues/1264)
        with suppress(ReadException):
            self._dst = (await self.client.get(rn.DAYLIGHT_SAVING_TIME)).value
        with suppress(ReadException):
            self._time_zone = (await self.client.get(rn.TIME_ZONE)).value
        self._update_matched_timezone()

    async def _is_register_readable(self, register_name: rn.RegisterName) -> bool:
        """Probe whether a register can be read and returns a valid value."""
        try:
            result = await self.client.get(register_name)
        except ReadException as err:
            _LOGGER.debug(
                "Register %s not readable on device %d: %s",
                register_name,
                self.client.unit_id,
                err,
            )
            return False
        return result.value is not None

    @property
    def _has_battery(self) -> bool:
        return self.battery_type != rv.StorageProductModel.NONE

    @property
    def _has_luna2000(self) -> bool:
        return rv.StorageProductModel.HUAWEI_LUNA2000 in (self.battery_1_type, self.battery_2_type)

    @cached_property
    def supports_active_power_fail_safe(self) -> bool:
        """Whether the inverter supports active power fail-safe derating."""
        return self._has_mask_bit(rn.FEATURE_MASK_3, rv.FeatureMask3.COMMUNICATION_FAIL_ACTIVE_POWER_DERATING)

    @cached_property
    def supports_active_power_limitation_mode(self) -> bool:
        """Whether the inverter supports active power limitation mode (47419).

        Inverters behind an EMMA can advertise 30215 bit 6 yet reject 47419 reads (IllegalDataValueError),
        cfr. https://github.com/wlcrs/huawei_solar/issues/1519. The EMMA has its own limitation mode (40101).
        """
        return self.supports_active_power_fail_safe and not isinstance(self._parent_controller, EMMADevice)

    @cached_property
    def supports_capacity_control(self) -> bool:
        """Whether the inverter supports battery capacity control."""
        return (
            self._has_battery
            and self._parent_controller is None
            and self._has_mask_bit(rn.FEATURE_MASK_3, rv.FeatureMask3.CAPACITY_CONTROL)
        )

    @cached_property
    def supports_dongle_charge_power_limit(self) -> bool:
        """Whether the inverter supports secondary grid-tied charge power limit."""
        return (
            self._has_battery
            and self._parent_controller is None
            and self._has_mask_bit(rn.FEATURE_MASK_3, rv.FeatureMask3.SECONDARY_GRID_TIED_CHARGE_POWER_LIMIT)
        )

    @cached_property
    def supports_charge_from_grid_power(self) -> bool:
        """Whether the inverter supports charge-from-grid power limits."""
        return (
            self._has_battery
            and self._parent_controller is None
            and self._has_mask_bit(rn.FEATURE_MASK_2, rv.FeatureMask2.BATTERY_CHARGE_DISCHARGE_LIMITS)
        )

    @cached_property
    def supports_discharge_power_adjustment(self) -> bool:
        """Whether the inverter supports discharge power adjustment."""
        return self.supports_charge_from_grid_power and self._has_mask_bit(
            rn.FEATURE_MASK_30306, rv.FeatureMask30306.DISCHARGE_POWER_ADJUSTMENT
        )

    @cached_property
    def supports_recharge(self) -> bool:
        """Whether the inverter supports the maintenance storage recharge feature.

        In FusionSolar app: Maintenance > Battery maintenance > Forced charge and discharge.
        Working mode = Recharge (or Maintenance charge).
        Combine registers: set STORAGE_RECHARGE_TARGET_SOC (47783) between 40% - 60%,
        then write 1 to STORAGE_RECHARGE_SIGNAL (47780) to start charging.
        """
        return (
            self._has_battery
            and self._parent_controller is None
            and self._has_luna2000
            and self._has_mask_bit(rn.FEATURE_MASK_30306, rv.FeatureMask30306.BATTERY_RECHARGE)
        )

    @cached_property
    def supports_tou_discharge_to_grid_and_load(self) -> bool:
        """Whether the inverter supports TOU discharge-to-grid-and-load mode."""
        return (
            self._has_battery
            and self._parent_controller is None
            and self._has_luna2000
            and self._has_mask_bit(rn.FEATURE_MASK_30343, rv.FeatureMask30343.TOU_DISCHARGE_TO_GRID_AND_LOAD)
        )

    @cached_property
    def supports_third_party_control(self) -> bool:
        """Whether the inverter supports third-party battery control."""
        return self._has_battery and self._has_mask_bit(rn.FEATURE_MASK_30283, rv.FeatureMask30283.THIRD_PARTY_CONTROL)

    @cached_property
    def supports_ess_low_power(self) -> bool:
        """Whether the inverter supports ESS low power mode."""
        return (
            self._has_battery
            and self._has_mask_bit(rn.FEATURE_MASK_30342, rv.FeatureMask30342.ESS_LOW_POWER)
            and self._ess_low_power_readable
        )

    @cached_property
    def supports_off_grid_mode(self) -> bool:
        """Whether the inverter supports off-grid mode (42045)."""
        return self._has_mask_bit(rn.FEATURE_MASK_30308, rv.FeatureMask30308.BACKUP_OFF_GRID_SWITCHING)

    @cached_property
    def supports_off_grid_switch(self) -> bool:
        """Whether the inverter supports switching to off-grid (47604)."""
        return self.supports_off_grid_mode and self._has_mask_bit(
            rn.FEATURE_MASK_30316, rv.FeatureMask30316.GRID_TIED_OFF_GRID_SWITCHING
        )

    @cached_property
    def supports_backup_voltage(self) -> bool:
        """Whether the inverter supports configuring independent-operation backup voltage."""
        return self.supports_off_grid_mode and self._has_mask_bit(
            rn.FEATURE_MASK_30320, rv.FeatureMask30320.VOLTAGE_IN_INDEPENDENT_OPERATION
        )

    @cached_property
    def supports_afci(self) -> bool:
        """Whether the inverter supports AFCI settings."""
        return self._has_mask_bit(rn.FEATURE_MASK_30309, rv.FeatureMask30309.AFCI)

    @cached_property
    def supports_insulation_threshold(self) -> bool:
        """Whether the inverter supports insulation resistance threshold settings."""
        return self._has_mask_bit(rn.FEATURE_MASK_30310, rv.FeatureMask30310.INSULATION_RESISTANCE_THRESHOLD)

    @cached_property
    def parameters_held_by_energy_manager(self) -> rv.ParameterLockFlags:
        """Inverter settings an energy manager (EMMA) holds. The FusionSolar app shows them read-only.

        Read once during setup (30341 bit 12, then 30298); reload the device to pick up a change.
        """
        if not self._has_mask_bit(rn.FEATURE_MASK_30341, rv.FeatureMask30341.PARAMETER_LOCK):
            return rv.ParameterLockFlags(0)
        flags = self._mask(rn.PARAMETER_LOCK_FLAGS)
        return rv.ParameterLockFlags(flags) if flags is not None else rv.ParameterLockFlags(0)

    def is_parameter_held_by_energy_manager(self, register_name: rn.RegisterName | str) -> bool:
        """Return whether an energy manager (EMMA) holds this inverter setting read-only."""
        flag = _PARAMETER_LOCK_REGISTER_FLAGS.get(rn.RegisterName(register_name))
        return flag is not None and flag in self.parameters_held_by_energy_manager

    def diagnostics_info(self) -> dict[str, Any]:
        """Return PII-free SUN2000 metadata, capabilities, and feature masks."""
        return {
            **super().diagnostics_info(),
            "firmware_version": getattr(self, "firmware_version", None),
            "software_version": getattr(self, "software_version", None),
            "pv_string_count": self.pv_string_count,
            "has_optimizers": self.has_optimizers,
            "battery_type": self.battery_type,
            "battery_1_type": self.battery_1_type,
            "battery_2_type": self.battery_2_type,
            "power_meter_type": self.power_meter_type,
            "supports_active_power_fail_safe": self.supports_active_power_fail_safe,
            "supports_active_power_limitation_mode": self.supports_active_power_limitation_mode,
            "supports_capacity_control": self.supports_capacity_control,
            "supports_dongle_charge_power_limit": self.supports_dongle_charge_power_limit,
            "supports_charge_from_grid_power": self.supports_charge_from_grid_power,
            "supports_discharge_power_adjustment": self.supports_discharge_power_adjustment,
            "supports_recharge": self.supports_recharge,
            "supports_tou_discharge_to_grid_and_load": self.supports_tou_discharge_to_grid_and_load,
            "supports_third_party_control": self.supports_third_party_control,
            "supports_ess_low_power": self.supports_ess_low_power,
            "supports_off_grid_mode": self.supports_off_grid_mode,
            "supports_off_grid_switch": self.supports_off_grid_switch,
            "supports_backup_voltage": self.supports_backup_voltage,
            "supports_afci": self.supports_afci,
            "supports_insulation_threshold": self.supports_insulation_threshold,
            "parameters_held_by_energy_manager": int(self.parameters_held_by_energy_manager),
        }

    def _update_matched_timezone(self) -> None:
        if self._time_zone is None:
            return
        offset = timedelta(minutes=self._time_zone) + (timedelta(hours=1) if self._dst else timedelta(0))
        self._adopt_matching_host_timezone(offset, device_dst=self._dst)

    def _handle_batch_read_error(
        self,
        queried_register_names: list[rn.RegisterName],
        exc: HuaweiSolarException,
    ) -> None:
        """Handle read errors in batch_update."""
        if any(regname in METER_REGISTERS for regname in queried_register_names):
            _LOGGER.info(
                "Fetching power meter registers failed. "
                "We'll assume that this is due to the power meter going offline and the registers "
                "becoming invalid as a result",
                exc_info=exc,
            )
            self.power_meter_online = False

        raise exc

    def _detect_state_changes(self, new_values: dict[rn.RegisterName, Result[Any]]) -> None:
        """Update state based on result of batch_update query.

        Used by subclasses to detect important changes.
        """
        # When there is a power outage, but the installation stays online with a backup box installed,
        # then the power meter goes offline. If we still try to query it, the inverter will close the connection.
        # To prevent this, we always check if the power meter is still online when the device status changes.
        #
        # cfr. https://gitlab.com/Emilv2/huawei-solar/-/merge_requests/9#note_1281471842

        if rn.DEVICE_STATUS in new_values:
            new_device_status = new_values[rn.DEVICE_STATUS].value
            if self._previous_device_status != new_device_status:
                _LOGGER.debug(
                    "Detected a device state change from %s to %s : resetting power meter online status",
                    self._previous_device_status,
                    new_device_status,
                )
                self.power_meter_online = False

            self._previous_device_status = new_device_status

        if rn.TIME_ZONE in new_values or rn.DAYLIGHT_SAVING_TIME in new_values:
            if rn.TIME_ZONE in new_values:
                self._time_zone = new_values[rn.TIME_ZONE].value
            if rn.DAYLIGHT_SAVING_TIME in new_values:
                self._dst = new_values[rn.DAYLIGHT_SAVING_TIME].value
            self._update_matched_timezone()

    def _has_utc_reference(self) -> bool:
        return self._use_host_timezone or self._time_zone is not None

    def _transform_own_datetime(self, value: datetime) -> datetime:
        if self._use_host_timezone:
            return super()._transform_own_datetime(value)
        if self._time_zone:
            value -= timedelta(minutes=self._time_zone)
        # if DST is in effect, we need to shift another hour.
        if self._dst:
            value -= timedelta(hours=1)

        return value.astimezone(tz=UTC)

    def _transform_register_values(self, register_name: rn.RegisterName, result: Result[Any]) -> Result[Any]:
        if isinstance(REGISTERS[register_name], TimestampRegister) and result.value is not None:
            assert isinstance(result.value, datetime)
            return Result(self._transform_datetime(result.value), result.unit)

        return result

    async def _filter_registers(self, register_names: list[rn.RegisterName]) -> list[rn.RegisterName]:
        result = register_names

        # Filter out power meter registers if the power meter is offline
        power_meter_register_names = {regname for regname in register_names if regname in METER_REGISTERS}
        if power_meter_register_names:
            # Do a check of the METER_STATUS register only if the power meter is marked offline
            if not self.power_meter_online:
                power_meter_online_register = await self._raw_get(rn.METER_STATUS)
                self.power_meter_online = power_meter_online_register.value == rv.MeterStatus.NORMAL

                _LOGGER.debug("Power meter online: %s", self.power_meter_online)

            # If it is still offline after the check then filter out all power meter registers
            if not self.power_meter_online:
                _LOGGER.debug(
                    "Removing power meter registers as the power meter is offline",
                )
                result = list(
                    filter(
                        lambda regname: regname == rn.METER_STATUS or regname not in power_meter_register_names,
                        register_names,
                    ),
                )

        return result

    async def _get_system_time(self) -> int | None:
        """Get the device-local wall-clock epoch for file queries."""
        if (controller := self._parent_controller) is not None:
            controller_epoch = await controller._get_local_epoch()  # noqa: SLF001 (same class hierarchy)
            if controller_epoch is not None:
                return controller_epoch

        return (await self.get(rn.SYSTEM_TIME_RAW)).value  # type: ignore[no-any-return]

    async def get_latest_optimizer_history_data(
        self,
    ) -> dict[int, OptimizerRealTimeData]:
        """Read the latest Optimizer History Data File from the inverter.

        Targets: SUN2000 inverters with connected Huawei optimizers.
        """
        # emulates behavior from FusionSolar app when current status of optimizers is queried
        end_time = await self._get_system_time()
        if end_time is None:
            msg = "Could not retrieve system time. Cannot proceed with reading optimizer data."
            raise ReadException(msg)
        start_time = end_time - 600

        file_data = await self.read_file(
            OptimizerRealTimeDataFile.FILE_TYPE,
            OptimizerRealTimeDataFile.query_within_timespan(start_time, end_time),
        )
        real_time_data = OptimizerRealTimeDataFile(file_data)

        if len(real_time_data.data_units) == 0:
            return {}

        # we only expect one element, but if more would be present,
        # then only the latest one is of interest (list is sorted time descending)
        latest_unit = real_time_data.data_units[0]

        return {opt.optimizer_address: opt for opt in latest_unit.optimizers}

    async def get_optimizer_system_information_data(
        self,
    ) -> dict[int, OptimizerSystemInformation]:
        """Read the Optimizer System Information Data File from the inverter.

        Targets: SUN2000 inverters with connected Huawei optimizers.
        """
        file_data = await self.read_file(OptimizerSystemInformationDataFile.FILE_TYPE)
        system_information_data = OptimizerSystemInformationDataFile(file_data)

        return {opt.optimizer_address: opt for opt in system_information_data.optimizers}

    @property
    def battery_type(self) -> rv.StorageProductModel:
        """The battery type present on this inverter."""
        if self.battery_1_type != rv.StorageProductModel.NONE:
            return self.battery_1_type
        return self.battery_2_type


def _compute_pv_registers(pv_string_count: int) -> list[str]:
    """Get the registers for the PV strings which were detected from the inverter."""
    if not (1 <= pv_string_count <= MAX_NUMBER_OF_PV_STRINGS):
        msg = f"Invalid PV string count {pv_string_count!r}: expected 1-{MAX_NUMBER_OF_PV_STRINGS}."
        raise HuaweiSolarException(msg)

    pv_registers = []
    for idx in range(1, pv_string_count + 1):
        pv_registers.extend(
            [
                getattr(rn, f"PV_{idx:02}_VOLTAGE"),
                getattr(rn, f"PV_{idx:02}_CURRENT"),
            ],
        )
    return pv_registers
