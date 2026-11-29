"""Higher-level access to Huawei Solar inverters."""

import logging
from collections.abc import Mapping
from contextlib import suppress
from datetime import UTC, datetime, timedelta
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

_LOGGER = logging.getLogger(__name__)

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
    supports_capacity_control: bool = False
    supports_ess_low_power: bool = False
    supports_off_grid_switch: bool = False
    supports_off_grid_mode: bool = False
    supports_backup_voltage: bool = False
    supports_afci: bool = False
    supports_insulation_threshold: bool = False
    supports_active_power_fail_safe: bool = False
    supports_active_power_limitation_mode: bool = False
    supports_dongle_charge_power_limit: bool = False
    supports_charge_from_grid_power: bool = False
    supports_discharge_power_adjustment: bool = False
    supports_tou_discharge_to_grid_and_load: bool = False
    supports_recharge: bool = False
    supports_third_party_control: bool = False
    """Whether the inverter supports the maintenance storage recharge feature.

    In FusionSolar app: Maintenance > Battery maintenance > Forced charge and discharge.
    Working mode = Recharge (or Maintenance charge).
    Combine registers: set STORAGE_RECHARGE_TARGET_SOC (47783) between 40% - 60%,
    then write 1 to STORAGE_RECHARGE_SIGNAL (47780) to start charging.
    """
    parameters_held_by_energy_manager: rv.ParameterLockFlags = rv.ParameterLockFlags(0)
    """Inverter settings an energy manager (EMMA) holds. The FusionSolar app shows them read-only.

    Read once during setup (30341 bit 12, then 30298); reload the device to pick up a change.
    """
    power_meter_online = False
    power_meter_type: rv.MeterType | None = None

    _pv_registers: list[str]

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
        masks: dict[rn.RegisterName, int | None] = {}
        masks.update(await self._read_feature_mask_batch(_FEATURE_MASK_BATCH_1))
        masks.update(await self._read_feature_mask_batch(_FEATURE_MASK_BATCH_2))

        raw_fm3 = masks.get(rn.FEATURE_MASK_3)
        feature_mask_3 = rv.FeatureMask3(raw_fm3) if raw_fm3 is not None else rv.FeatureMask3(0)
        self.supports_active_power_fail_safe = bool(
            feature_mask_3 & rv.FeatureMask3.COMMUNICATION_FAIL_ACTIVE_POWER_DERATING
        )
        self.supports_active_power_limitation_mode = self.supports_active_power_fail_safe

        await self._populate_backup_support(masks)
        await self._populate_protection_support(masks)

        await self._populate_parameters_held_by_energy_manager(masks)

        await self._populate_battery_feature_support(feature_mask_3, masks)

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

    async def _read_feature_mask_batch(self, names: list[rn.RegisterName]) -> dict[rn.RegisterName, int | None]:
        """Read a bounded batch of feature masks in one Modbus request."""
        try:
            results = await self.client.get_multiple_as_dict(names)
        except ReadException:
            _LOGGER.debug("Feature mask batch %s not supported by device %d", ", ".join(names), self.client.unit_id)
            return {}
        return {name: result.value if isinstance(result.value, int) else None for name, result in results.items()}

    async def _read_feature_mask(self, register_name: rn.RegisterName) -> int | None:
        """Read a feature mask register, returning None if unsupported or invalid."""
        try:
            result = await self.client.get(register_name)
        except ReadException:
            _LOGGER.debug("Feature mask %s not supported by device %d", register_name, self.client.unit_id)
            return None
        return result.value if isinstance(result.value, int) else None

    async def _get_feature_mask(
        self,
        register_name: rn.RegisterName,
        masks: Mapping[rn.RegisterName, int | None] | None,
    ) -> int | None:
        """Return a pre-fetched feature mask when available, otherwise read it individually."""
        if masks is not None:
            return masks.get(register_name)
        return await self._read_feature_mask(register_name)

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

    async def _populate_battery_feature_support(
        self,
        feature_mask_3: rv.FeatureMask3,
        masks: Mapping[rn.RegisterName, int | None] | None = None,
    ) -> None:
        """Check battery-related feature masks to determine supported capabilities."""
        if self.battery_type == rv.StorageProductModel.NONE:
            return

        has_luna2000 = rv.StorageProductModel.HUAWEI_LUNA2000 in (
            self.battery_1_type,
            self.battery_2_type,
        )

        if self._parent_controller is None:
            self.supports_capacity_control = bool(feature_mask_3 & rv.FeatureMask3.CAPACITY_CONTROL)
            self.supports_dongle_charge_power_limit = bool(
                feature_mask_3 & rv.FeatureMask3.SECONDARY_GRID_TIED_CHARGE_POWER_LIMIT
            )

            feature_mask_2 = await self._get_feature_mask(rn.FEATURE_MASK_2, masks)
            feature_mask_30306 = await self._get_feature_mask(rn.FEATURE_MASK_30306, masks)

            self.supports_charge_from_grid_power = feature_mask_2 is not None and bool(
                feature_mask_2 & rv.FeatureMask2.BATTERY_CHARGE_DISCHARGE_LIMITS
            )
            self.supports_discharge_power_adjustment = (
                self.supports_charge_from_grid_power
                and feature_mask_30306 is not None
                and bool(feature_mask_30306 & rv.FeatureMask30306.DISCHARGE_POWER_ADJUSTMENT)
            )
            self.supports_recharge = (
                has_luna2000
                and feature_mask_30306 is not None
                and bool(feature_mask_30306 & rv.FeatureMask30306.BATTERY_RECHARGE)
            )

            feature_mask_30343 = await self._get_feature_mask(rn.FEATURE_MASK_30343, masks) if has_luna2000 else None
            self.supports_tou_discharge_to_grid_and_load = feature_mask_30343 is not None and bool(
                feature_mask_30343 & rv.FeatureMask30343.TOU_DISCHARGE_TO_GRID_AND_LOAD
            )

        feature_mask_30283 = await self._get_feature_mask(rn.FEATURE_MASK_30283, masks)
        self.supports_third_party_control = feature_mask_30283 is not None and bool(
            feature_mask_30283 & rv.FeatureMask30283.THIRD_PARTY_CONTROL
        )

        # Some setups advertise 30342 bit 4 yet reject 47842 reads (e.g. IllegalDataValueError).
        feature_mask_30342 = await self._get_feature_mask(rn.FEATURE_MASK_30342, masks)
        self.supports_ess_low_power = (
            feature_mask_30342 is not None
            and bool(feature_mask_30342 & rv.FeatureMask30342.ESS_LOW_POWER)
            and await self._is_register_readable(rn.STORAGE_ESS_LOW_POWER)
        )

    async def _populate_backup_support(
        self,
        masks: Mapping[rn.RegisterName, int | None] | None = None,
    ) -> None:
        """Check the feature masks that gate the off-grid switch and the backup voltage."""
        feature_mask_30308 = await self._get_feature_mask(rn.FEATURE_MASK_30308, masks)
        supports_backup_off_grid = feature_mask_30308 is not None and bool(
            feature_mask_30308 & rv.FeatureMask30308.BACKUP_OFF_GRID_SWITCHING
        )

        # Off-grid mode (42045) is gated by 30308 bit 10 alone, like in the app; the off-grid switch also needs 30316.
        self.supports_off_grid_mode = supports_backup_off_grid

        # The FusionSolar app only offers "Switch to off-grid" (47604) when bit 1 of 30316 is set as well. An inverter
        # behind an EMMA with a SmartGuard has it cleared, and writing 47604 there has no effect: the SmartGuard
        # switches the backup loads.
        feature_mask_30316 = (
            await self._get_feature_mask(rn.FEATURE_MASK_30316, masks) if supports_backup_off_grid else None
        )
        self.supports_off_grid_switch = feature_mask_30316 is not None and bool(
            feature_mask_30316 & rv.FeatureMask30316.GRID_TIED_OFF_GRID_SWITCHING
        )

        feature_mask_30320 = await self._get_feature_mask(rn.FEATURE_MASK_30320, masks)
        self.supports_backup_voltage = (
            supports_backup_off_grid
            and feature_mask_30320 is not None
            and bool(feature_mask_30320 & rv.FeatureMask30320.VOLTAGE_IN_INDEPENDENT_OPERATION)
        )

    async def _populate_parameters_held_by_energy_manager(
        self,
        masks: Mapping[rn.RegisterName, int | None] | None = None,
    ) -> None:
        """Read which settings an energy manager holds (30298), only in force while bit 12 of 30341 is set."""
        feature_mask_30341 = await self._get_feature_mask(rn.FEATURE_MASK_30341, masks)
        if feature_mask_30341 is None or not feature_mask_30341 & rv.FeatureMask30341.PARAMETER_LOCK:
            return

        parameter_lock_flags = await self._get_feature_mask(rn.PARAMETER_LOCK_FLAGS, masks)
        if parameter_lock_flags is not None:
            self.parameters_held_by_energy_manager = rv.ParameterLockFlags(parameter_lock_flags)

    async def _populate_protection_support(
        self,
        masks: Mapping[rn.RegisterName, int | None] | None = None,
    ) -> None:
        """Check the feature masks that gate the AFCI and insulation resistance settings, like the FusionSolar app."""
        feature_mask_30309 = await self._get_feature_mask(rn.FEATURE_MASK_30309, masks)
        self.supports_afci = feature_mask_30309 is not None and bool(feature_mask_30309 & rv.FeatureMask30309.AFCI)

        feature_mask_30310 = await self._get_feature_mask(rn.FEATURE_MASK_30310, masks)
        self.supports_insulation_threshold = feature_mask_30310 is not None and bool(
            feature_mask_30310 & rv.FeatureMask30310.INSULATION_RESISTANCE_THRESHOLD
        )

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
