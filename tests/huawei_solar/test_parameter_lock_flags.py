"""Tests for the inverter settings an energy manager holds (30298 + 30341 bit 12)."""

from huawei_solar.device.emma import EMMADevice
from huawei_solar.device.sun2000 import SUN2000Device
from huawei_solar.registers import REGISTERS

from huawei_solar import register_names as rn
from huawei_solar import register_values as rv


def test_parameter_lock_registers() -> None:
    """Both registers are single read-only U16 registers on the inverter."""
    for name, address in ((rn.PARAMETER_LOCK_FLAGS, 30298), (rn.FEATURE_MASK_30341, 30341)):
        register = REGISTERS[name]
        assert (register.register, register.length, register.writeable) == (address, 1, False)


def test_reference_plant_values() -> None:
    """SUN2000-12K-MAP0 behind an EMMA-A02 (2026-11-15): 30298 = 0x00E7, 30341 = 0x3023."""
    flags = REGISTERS[rn.PARAMETER_LOCK_FLAGS].decode((0x00E7,)).value
    mask = REGISTERS[rn.FEATURE_MASK_30341].decode((0x3023,)).value

    assert mask & rv.FeatureMask30341.PARAMETER_LOCK
    assert flags == (
        rv.ParameterLockFlags.ACTIVE_POWER_PERCENTAGE_DERATING
        | rv.ParameterLockFlags.ACTIVE_POWER_DERATING_KW
        | rv.ParameterLockFlags.ACTIVE_POWER_FIXED_VALUE_DERATING
        | rv.ParameterLockFlags.CHARGE_FROM_GRID
        | rv.ParameterLockFlags.GRID_CHARGE_MAXIMUM_POWER
        | rv.ParameterLockFlags.GRID_CHARGE_CUTOFF_SOC
    )
    assert not flags & rv.ParameterLockFlags.END_OF_CHARGE_SOC


def test_invalid_value_decodes_to_none() -> None:
    """0xFFFF is the U16 invalid value."""
    assert REGISTERS[rn.PARAMETER_LOCK_FLAGS].decode((0xFFFF,)).value is None


async def test_held_parameters_read_when_mask_bit_set(sun2000_device: SUN2000Device) -> None:
    """With bit 12 of 30341 set, 30298 tells which settings the energy manager holds."""
    sun2000_device._feature_masks = {
        rn.FEATURE_MASK_30341: rv.FeatureMask30341(0x3023),
        rn.PARAMETER_LOCK_FLAGS: rv.ParameterLockFlags(0x00E7),
    }

    assert sun2000_device.parameters_held_by_energy_manager == rv.ParameterLockFlags(0x00E7)


async def test_held_parameters_ignored_when_mask_bit_cleared(sun2000_device: SUN2000Device) -> None:
    """Without bit 12 of 30341, 30298 is not in force and is ignored."""
    sun2000_device._feature_masks = {
        rn.FEATURE_MASK_30341: rv.FeatureMask30341(0x2023),
        rn.PARAMETER_LOCK_FLAGS: rv.ParameterLockFlags(0x00E7),
    }

    assert sun2000_device.parameters_held_by_energy_manager == rv.ParameterLockFlags(0)


async def test_held_parameters_empty_when_mask_not_supported(sun2000_device: SUN2000Device) -> None:
    """An inverter that rejects 30341 holds nothing for an energy manager."""
    sun2000_device._feature_masks = {}

    assert sun2000_device.parameters_held_by_energy_manager == rv.ParameterLockFlags(0)


async def test_held_parameters_empty_when_flags_invalid(sun2000_device: SUN2000Device) -> None:
    """With bit 12 set but 30298 reading 0xFFFF (decoded to None), nothing is held."""
    sun2000_device._feature_masks = {
        rn.FEATURE_MASK_30341: rv.FeatureMask30341(0x3023),
        rn.PARAMETER_LOCK_FLAGS: None,
    }

    assert sun2000_device.parameters_held_by_energy_manager == rv.ParameterLockFlags(0)


async def test_held_parameters_empty_when_flags_unreadable(sun2000_device: SUN2000Device) -> None:
    """With bit 12 set but 30298 missing, nothing is held and setup continues."""
    sun2000_device._feature_masks = {
        rn.FEATURE_MASK_30341: rv.FeatureMask30341(0x3023),
    }

    assert sun2000_device.parameters_held_by_energy_manager == rv.ParameterLockFlags(0)


async def test_is_parameter_held_by_energy_manager(sun2000_device: SUN2000Device) -> None:
    """is_parameter_held_by_energy_manager maps register names to their lock bit in 30298."""
    sun2000_device._feature_masks = {
        rn.FEATURE_MASK_30341: rv.FeatureMask30341(0x3023),
        rn.PARAMETER_LOCK_FLAGS: rv.ParameterLockFlags(0x00E7),
    }

    assert sun2000_device.is_parameter_held_by_energy_manager(rn.ACTIVE_POWER_PERCENTAGE_DERATING) is True
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.ACTIVE_POWER_FIXED_VALUE_DERATING) is True
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.STORAGE_CHARGE_FROM_GRID_FUNCTION) is True
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.STORAGE_POWER_OF_CHARGE_FROM_GRID) is True
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.STORAGE_GRID_CHARGE_CUTOFF_STATE_OF_CHARGE) is True
    # Bits not set in 0x00E7
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.STORAGE_CHARGING_CUTOFF_CAPACITY) is False
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.STORAGE_DISCHARGING_CUTOFF_CAPACITY) is False
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.REACTIVE_POWER_COMPENSATION) is False
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.POWER_FACTOR_2) is False
    # Unrelated register and raw string input
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.ACTIVE_POWER) is False
    assert sun2000_device.is_parameter_held_by_energy_manager("active_power_percentage_derating") is True


async def test_is_parameter_held_by_energy_manager_when_mask_cleared_or_non_sun2000(
    sun2000_device: SUN2000Device,
) -> None:
    """Cleared 30341 lock bit or non-SUN2000 devices never hold parameters."""
    sun2000_device._feature_masks = {
        rn.FEATURE_MASK_30341: rv.FeatureMask30341(0x2023),
        rn.PARAMETER_LOCK_FLAGS: rv.ParameterLockFlags(0x00E7),
    }
    assert sun2000_device.is_parameter_held_by_energy_manager(rn.ACTIVE_POWER_PERCENTAGE_DERATING) is False

    emma = EMMADevice(sun2000_device.client, "SmartHEMS")
    assert emma.is_parameter_held_by_energy_manager(rn.ACTIVE_POWER_PERCENTAGE_DERATING) is False
