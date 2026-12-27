"""Huawei EMMA (SmartHEMS) device support."""

import logging
from contextlib import suppress
from datetime import UTC, datetime, timedelta
from functools import cached_property
from typing import Any

from huawei_solar import register_names as rn
from huawei_solar import register_values as rv
from huawei_solar.exceptions import HuaweiSolarException, ReadException
from huawei_solar.register_definitions import Result

from .base import HuaweiSolarDevice

_LOGGER = logging.getLogger(__name__)


class EMMADevice(HuaweiSolarDevice):
    """A Huawei EMMA device.

    Also called 'SmartHEMS' by Huawei.
    """

    # EMMA is a mount master whose active alarms use the HEMS control-word flag layout (bits 11/10).
    _is_mount_master = True
    _uses_hems_alarm_layout = True

    software_version: str
    battery_type: rv.StorageProductModel = rv.StorageProductModel.NONE
    has_battery: bool = False
    supports_system_state: bool = False
    supports_active_alarm_counts: bool = False
    _capacity_control_fallback: bool = False
    _utc_offset: timedelta | None = None

    @classmethod
    def supports_device(cls, model_name: str) -> bool:
        """Check if this class support the given device."""
        return model_name.startswith("SmartHEMS")

    async def has_write_permission(self) -> bool:
        """EMMA always gives write access."""
        return True

    async def _populate_additional_fields(self) -> None:
        (
            serial_number_result,
            software_version_result,
        ) = await self.client.get_multiple(
            [
                rn.SERIAL_NUMBER,
                rn.EMMA_SOFTWARE_VERSION,
            ],
        )
        self.serial_number = serial_number_result.value
        self.software_version = software_version_result.value

        self.model_name = (await self.client.get(rn.EMMA_MODEL)).value

        with suppress(ReadException):
            local_time_result = await self.client.get(rn.EMMA_LOCAL_TIME)
            system_time_result = await self.client.get(rn.EMMA_SYSTEM_TIME)
            self._update_utc_offset(local_time_result.value, system_time_result.value)

        await self._populate_feature_support()
        await self._populate_app_feature_support()

    async def _probe_battery_presence(self, *, model_supported: bool) -> bool:
        """Fall back to EMMA ESS telemetry registers when 30706 reports NONE or is unsupported."""
        ess_supported = False
        try:
            rated_capacity = (await self.client.get(rn.RATED_ESS_CAPACITY)).value
            ess_supported = True
            if rated_capacity is not None and rated_capacity > 0:
                return True
        except ReadException:
            _LOGGER.debug("EMMA rated ESS capacity not supported by device %d", self.client.unit_id)

        try:
            soc = (await self.client.get(rn.STATE_OF_CAPACITY)).value
            ess_supported = True
            if soc is not None:
                return True
        except ReadException:
            _LOGGER.debug("EMMA state of capacity not supported by device %d", self.client.unit_id)

        # If neither 30706 nor the ESS telemetry registers are supported, assume a battery may be present
        # to preserve backwards compatibility with older firmware.
        return not model_supported and not ess_supported

    async def _populate_feature_support(self) -> None:
        """Check site battery model and feature flags to determine supported capabilities."""
        model_supported = True
        try:
            battery_type = (await self.client.get(rn.EMMA_BATTERY_PRODUCT_MODEL)).value
            self.battery_type = battery_type if battery_type is not None else rv.StorageProductModel.NONE
        except ReadException:
            _LOGGER.debug("EMMA battery product model not supported by device %d", self.client.unit_id)
            self.battery_type = rv.StorageProductModel.NONE
            model_supported = False

        if self.battery_type != rv.StorageProductModel.NONE:
            self.has_battery = True
        else:
            self.has_battery = await self._probe_battery_presence(model_supported=model_supported)

        self._feature_masks.update(await self._read_feature_mask_batch([rn.EMMA_FEATURE_MASK_30164]))

        if (
            self.has_battery
            and self.battery_type != rv.StorageProductModel.LG_RESU
            and self._mask(rn.EMMA_FEATURE_MASK_30164) is None
        ):
            # Older EMMA firmware may not expose register 30164 (or may return 0xFFFFFFFF);
            # fall back to probing register 40200 directly.
            try:
                await self.client.get(rn.EMMA_CAPACITY_CONTROL_MODE)
                self._capacity_control_fallback = True
            except ReadException:
                _LOGGER.debug("EMMA capacity control not supported by device %d", self.client.unit_id)
                self._capacity_control_fallback = False

    async def _populate_app_feature_support(self) -> None:
        """Probe registers taken from the FusionSolar app: system state, alarm counts, backup and time settings.

        They are not in the public interface definitions, so entities are only created when this EMMA answers them.
        An exception reply or a timeout means "not supported"; a dropped connection still fails the setup so it is
        retried.
        """
        try:
            await self.client.get(rn.EMMA_SYSTEM_STATE)
            self.supports_system_state = True
        except (ReadException, TimeoutError) as err:
            _LOGGER.debug("EMMA system state not available on device %d: %s", self.client.unit_id, err)
        try:
            await self.client.get_multiple(
                [
                    rn.EMMA_ACTIVE_ALARMS_CRITICAL,
                    rn.EMMA_ACTIVE_ALARMS_MAJOR,
                    rn.EMMA_ACTIVE_ALARMS_MINOR,
                    rn.EMMA_ACTIVE_ALARMS_WARNING,
                ],
            )
            self.supports_active_alarm_counts = True
        except (ReadException, TimeoutError) as err:
            _LOGGER.debug("EMMA active alarm counts not available on device %d: %s", self.client.unit_id, err)

        # Feature mask 30122 tells which backup and time settings the FusionSolar app shows for this EMMA.
        self._feature_masks.update(
            await self._read_feature_mask_batch([rn.EMMA_FEATURE_MASK_30122], ignore_timeout=True)
        )

    @cached_property
    def supports_power_limited_grid_connection(self) -> bool:
        """Whether the EMMA supports power-limited grid connection (inverted bit in 30164)."""
        # Register 30164 is an inverted (hide/disable) bitmask: bit == 1 disables the feature.
        mask = self._mask(rn.EMMA_FEATURE_MASK_30164)
        return mask is None or not bool(mask & rv.EmmaFeatureMask30164.POWER_LIMITED_GRID_CONNECTION)

    @cached_property
    def supports_di_scheduling(self) -> bool:
        """Whether the EMMA supports DI scheduling (inverted bit in 30164)."""
        mask = self._mask(rn.EMMA_FEATURE_MASK_30164)
        return mask is None or not bool(mask & rv.EmmaFeatureMask30164.DI_SCHEDULING)

    @cached_property
    def supports_capacity_control(self) -> bool:
        """Whether the EMMA supports battery capacity control."""
        if not self.has_battery or self.battery_type == rv.StorageProductModel.LG_RESU:
            return False
        mask = self._mask(rn.EMMA_FEATURE_MASK_30164)
        if mask is not None:
            return not bool(mask & rv.EmmaFeatureMask30164.CAPACITY_CONTROL)
        return self._capacity_control_fallback

    @cached_property
    def supports_backup_settings(self) -> bool:
        """Whether the EMMA supports backup seamless switch settings."""
        return self._has_mask_bit(rn.EMMA_FEATURE_MASK_30122, rv.EmmaFeatureMask30122.BACKUP_SEAMLESS_SWITCH)

    @cached_property
    def supports_power_supply_configuration(self) -> bool:
        """Whether the EMMA supports generator and mains anomaly detection settings."""
        return self._has_mask_bit(
            rn.EMMA_FEATURE_MASK_30122, rv.EmmaFeatureMask30122.GENERATOR_AND_MAINS_ANOMALY_DETECTION
        )

    @cached_property
    def supports_time_settings(self) -> bool:
        """Whether the EMMA supports NTP clock source settings."""
        return self._has_mask_bit(rn.EMMA_FEATURE_MASK_30122, rv.EmmaFeatureMask30122.NTP_CLOCK_SOURCE)

    @cached_property
    def supports_estimated_backup_time(self) -> bool:
        """Whether the EMMA supports off-grid backup time estimation."""
        return self._has_mask_bit(rn.EMMA_FEATURE_MASK_30122, rv.EmmaFeatureMask30122.OFF_GRID_BACKUP_TIME)

    def diagnostics_info(self) -> dict[str, Any]:
        """Return PII-free EMMA metadata, capabilities, and feature masks."""
        return {
            **super().diagnostics_info(),
            "software_version": getattr(self, "software_version", None),
            "battery_type": self.battery_type,
            "has_battery": self.has_battery,
            "supports_system_state": self.supports_system_state,
            "supports_active_alarm_counts": self.supports_active_alarm_counts,
            "supports_capacity_control": self.supports_capacity_control,
            "supports_power_limited_grid_connection": self.supports_power_limited_grid_connection,
            "supports_di_scheduling": self.supports_di_scheduling,
            "supports_backup_settings": self.supports_backup_settings,
            "supports_power_supply_configuration": self.supports_power_supply_configuration,
            "supports_time_settings": self.supports_time_settings,
            "supports_estimated_backup_time": self.supports_estimated_backup_time,
        }

    def _update_utc_offset(self, local_time: object, system_time: object) -> None:
        """Update the derived UTC offset from raw EMMA local and system times."""
        if isinstance(local_time, datetime) and isinstance(system_time, datetime):
            diff_minutes = round((local_time - system_time).total_seconds() / 60)
            self._utc_offset = timedelta(minutes=diff_minutes)
            self._adopt_matching_host_timezone(self._utc_offset)

    def _has_utc_reference(self) -> bool:
        return self._use_host_timezone or self._utc_offset is not None

    async def _refresh_utc_offset(self) -> None:
        """Derive the UTC offset again from 31003 - 40470, so that a DST change since start-up is followed.

        Called before alarm or performance data files are read, with the update lock held. If the registers cannot be
        read, the offset found at start-up is kept.
        """
        with suppress(HuaweiSolarException, TimeoutError):
            local_time = (await self.client.get(rn.EMMA_LOCAL_TIME)).value
            system_time = (await self.client.get(rn.EMMA_SYSTEM_TIME)).value
            self._update_utc_offset(local_time, system_time)

    async def _get_local_epoch(self) -> int | None:
        """Return the EMMA's current local wall-clock epoch for mounted devices."""
        async with self.update_lock:
            emma_local_time = (await self.client.get(rn.EMMA_LOCAL_TIME)).value
        return int(emma_local_time.timestamp()) if isinstance(emma_local_time, datetime) else None

    def _transform_own_datetime(self, value: datetime) -> datetime:
        if self._use_host_timezone:
            return super()._transform_own_datetime(value)
        if self._utc_offset:
            value -= self._utc_offset

        return value.astimezone(tz=UTC)

    def _transform_register_values(self, register_name: rn.RegisterName, result: Result[Any]) -> Result[Any]:
        # EMMA_SYSTEM_TIME (40470) is already in true UTC; EMMA_LOCAL_TIME (31003) and EMMA_LAST_NTP_SYNC_TIME (31008)
        # hold local wall-clock time.
        if register_name in (rn.EMMA_LOCAL_TIME, rn.EMMA_LAST_NTP_SYNC_TIME) and result.value is not None:
            assert isinstance(result.value, datetime)
            return Result(self._transform_datetime(result.value), result.unit)

        return result
