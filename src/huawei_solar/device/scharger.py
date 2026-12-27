"""Huawei SCharger device support."""

from functools import cached_property
from typing import Any

from huawei_solar import register_names as rn
from huawei_solar import register_values as rv

from .base import HuaweiSolarDevice


class SChargerDevice(HuaweiSolarDevice):
    """An SCharger device."""

    software_version: str

    @classmethod
    def supports_device(cls, model_name: str) -> bool:
        """Check if this class support the given device."""
        return model_name.startswith("FusionCharge")

    async def _populate_additional_fields(self) -> None:
        (
            serial_number_result,
            software_version_result,
        ) = await self.client.get_multiple(
            [
                rn.CHARGER_ESN,
                rn.CHARGER_SOFTWARE_VERSION,
            ],
        )
        self.serial_number = serial_number_result.value
        self.software_version = software_version_result.value

        self.model_name = (await self.client.get(rn.CHARGER_MODEL)).value

        # The FusionSolar app only shows random-delay charging when bit 2 of feature mask 4 is set. An unreadable mask
        # keeps the settings, as before this check existed.
        self._feature_masks = await self._read_feature_mask_batch([rn.CHARGER_FEATURE_MASK_4], ignore_timeout=True)

    @cached_property
    def supports_random_delay(self) -> bool:
        """False only when feature mask 4 is readable and does not offer random-delay charging (40200 / 40202)."""
        mask = self._mask(rn.CHARGER_FEATURE_MASK_4)
        return mask is None or bool(mask & rv.ChargerFeatureMask4.RANDOM_DELAY_AND_UNDERVOLTAGE)

    def diagnostics_info(self) -> dict[str, Any]:
        """Return PII-free SCharger metadata and capabilities."""
        return {
            **super().diagnostics_info(),
            "software_version": getattr(self, "software_version", None),
            "supports_random_delay": self.supports_random_delay,
        }
