"""Tests for HuaweiSolarDevice base helpers."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any

from huawei_solar.device.emma import EMMADevice
from huawei_solar.device.scharger import SChargerDevice
from huawei_solar.device.sdongle import SDongleDevice
from huawei_solar.device.smart_ac_gun import SmartAcGunDevice
from huawei_solar.device.smartguard import SmartGuardDevice
from huawei_solar.device.smartlogger import SmartLoggerDevice

from huawei_solar import register_names as rn
from huawei_solar import register_values as rv
from huawei_solar.register_definitions import Result

if TYPE_CHECKING:
    import pytest
    from huawei_solar.device.sun2000 import SUN2000Device


async def test_batch_update_skips_unknown_registers_with_warning(
    sun2000_device: SUN2000Device,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Unknown register names passed to batch_update are warned and skipped instead of raising KeyError."""
    queried: list[list[rn.RegisterName]] = []

    async def fake_get_multiple_as_dict(names: list[rn.RegisterName]) -> dict[rn.RegisterName, Result[Any]]:
        queried.append(names)
        return {name: Result(100, "W") for name in names}

    monkeypatch.setattr(sun2000_device.client, "get_multiple_as_dict", fake_get_multiple_as_dict)
    caplog.set_level(logging.WARNING)

    result = await sun2000_device.batch_update([rn.ACTIVE_POWER, rn.RegisterName("nonexistent_register")])

    assert result == {rn.ACTIVE_POWER: Result(100, "W")}
    assert queried == [[rn.ACTIVE_POWER]]
    assert "Unknown register name passed to batch_update: nonexistent_register" in caplog.text


async def test_batch_update_returns_empty_when_all_registers_unknown(
    sun2000_device: SUN2000Device,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """When only unknown registers are passed, batch_update returns {} without querying the client."""
    called = False

    async def fake_get_multiple_as_dict(_names: list[rn.RegisterName]) -> dict[rn.RegisterName, Result[Any]]:
        nonlocal called
        called = True
        return {}

    monkeypatch.setattr(sun2000_device.client, "get_multiple_as_dict", fake_get_multiple_as_dict)

    assert await sun2000_device.batch_update([rn.RegisterName("unknown_only")]) == {}
    assert called is False


def test_sun2000_diagnostics_info_includes_masks_and_omits_serial(sun2000_device: SUN2000Device) -> None:
    """SUN2000Device.diagnostics_info() formats feature masks as hex and never includes PII."""
    sun2000_device.serial_number = "SECRET_INV_SN"
    sun2000_device.firmware_version = "V100R001"
    sun2000_device.software_version = "V200R024"
    sun2000_device._feature_masks = {
        rn.FEATURE_MASK_30341: rv.FeatureMask30341(0x3023),
        rn.FEATURE_MASK_3: rv.FeatureMask3(0x0040),
        rn.PARAMETER_LOCK_FLAGS: rv.ParameterLockFlags(0x00E7),
        rn.FEATURE_MASK_30306: None,
    }

    info = sun2000_device.diagnostics_info()

    assert "serial_number" not in info
    assert info["_type"] == "SUN2000Device"
    assert info["model_name"] == sun2000_device.model_name
    assert info["unit_id"] == sun2000_device.client.unit_id
    assert info["firmware_version"] == "V100R001"
    assert info["software_version"] == "V200R024"
    assert info["parameters_held_by_energy_manager"] == 0x00E7
    assert info["feature_masks"] == {
        str(rn.FEATURE_MASK_3): "0x0040",
        str(rn.PARAMETER_LOCK_FLAGS): "0x00e7",
        str(rn.FEATURE_MASK_30306): None,
        str(rn.FEATURE_MASK_30341): "0x3023",
    }
    assert list(info["feature_masks"].keys()) == [
        str(rn.FEATURE_MASK_3),
        str(rn.PARAMETER_LOCK_FLAGS),
        str(rn.FEATURE_MASK_30306),
        str(rn.FEATURE_MASK_30341),
    ]


def test_subclass_diagnostics_info_omit_serial_numbers(sun2000_device: SUN2000Device) -> None:
    """All device subclasses provide PII-free diagnostics_info()."""
    client = sun2000_device.client

    emma = EMMADevice(client, "SmartHEMS")
    emma.serial_number = "SECRET_EMMA_SN"
    emma.software_version = "V100R024"
    emma._feature_masks = {rn.EMMA_FEATURE_MASK_30164: 0x0001}

    scharger = SChargerDevice(client, "FusionCharge")
    scharger.serial_number = "SECRET_CHARGER_SN"
    scharger.software_version = "V100R023"

    smartguard = SmartGuardDevice(client, "SmartGuard")
    smartguard.serial_number = "SECRET_SG_SN"
    smartguard.phase_type = rv.SmartGuardPhaseType.THREE_PHASE
    smartguard.supports_grid_switchover = True

    smartlogger = SmartLoggerDevice(client, "SmartLogger")
    smartlogger.serial_number = "SECRET_SL_SN"
    smartlogger.software_version = "V300R023"

    gun = SmartAcGunDevice(client, "SmartAcGun")
    gun.serial_number = "SECRET_GUN_SN"
    gun.software_version = "V100R023"

    sdongle = SDongleDevice(client, "SDongleA-05")
    sdongle.serial_number = "SECRET_DONGLE_SN"

    for dev in (emma, scharger, smartguard, smartlogger, gun, sdongle):
        info = dev.diagnostics_info()
        assert "serial_number" not in info
        assert info["_type"] == type(dev).__name__
        assert info["model_name"] == dev.model_name
        assert info["unit_id"] == client.unit_id

    assert emma.diagnostics_info()["feature_masks"] == {str(rn.EMMA_FEATURE_MASK_30164): "0x0001"}
    assert scharger.diagnostics_info()["supports_random_delay"] is True
    assert smartguard.diagnostics_info()["supports_grid_switchover"] is True
    assert smartlogger.diagnostics_info()["software_version"] == "V300R023"
    assert gun.diagnostics_info()["software_version"] == "V100R023"
    assert "feature_masks" not in sdongle.diagnostics_info()
