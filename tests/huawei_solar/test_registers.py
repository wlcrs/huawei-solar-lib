"""Check if the register config is correct."""

import logging
import struct

import huawei_solar.register_values as rv
import pytest
from huawei_solar.registers import EMMA_POWER_METER_REGISTERS, EMMA_REGISTERS, REGISTERS

from huawei_solar import register_names as rn
from huawei_solar.register_definitions import Result, TargetDevice

_LOGGER = logging.getLogger(__name__)


@pytest.mark.parametrize("target_device", list(TargetDevice))
def test_register_config(target_device: TargetDevice) -> None:
    """Parse all REGISTERS and check for correct order and potential overlaps."""
    registers = [r for r in REGISTERS.values() if target_device in r.target_device]
    registers.sort(key=lambda x: x.register)

    for idx in range(1, len(registers)):
        if registers[idx].register in [32066, 32072, 40000]:
            # skip these registers, as they have multiple entries
            continue
        if registers[idx - 1].register + registers[idx - 1].length > registers[idx].register:
            msg = (
                f"Requested registers must be in monotonically increasing order, "
                f"but {registers[idx - 1].register} + {registers[idx - 1].length} > {registers[idx].register}!"
            )
            raise ValueError(msg)
        if registers[idx - 1].register + registers[idx - 1].length < registers[idx].register:
            _LOGGER.info(
                "There is a gap between %s and %s!",
                {registers[idx - 1].register},
                {registers[idx].register},
            )


def test_all_register_names_have_a_register() -> None:
    """Check that all register names have a corresponding register defined."""
    register_names_without_register = []

    for register_name in dir(rn):
        if register_name.startswith("_"):
            continue
        register_value = getattr(rn, register_name)
        if not isinstance(register_value, str):
            continue
        if register_value not in REGISTERS:
            register_names_without_register.append(register_name)

    assert not register_names_without_register, f"Register names without a register: {register_names_without_register}"


def test_storage_unit_1_state_of_health_register() -> None:
    """Verify STORAGE_UNIT_1_STATE_OF_HEALTH (37005) decoding."""
    register = REGISTERS[rn.STORAGE_UNIT_1_STATE_OF_HEALTH]
    decoded = register.decode((985,))
    assert decoded.value == 98.5
    assert decoded.unit == "%"
    assert register.decode((0xFFFF,)).value is None


@pytest.mark.parametrize(("raw", "percent"), [(0, 0.0), (123, 12.3), (1000, 100.0)])
def test_emma_maximum_feed_grid_power_percent(raw: int, percent: float) -> None:
    register = REGISTERS[rn.EMMA_MAXIMUM_FEED_GRID_POWER_PERCENT]
    assert register.format == "h"
    assert register.decode((raw,)) == Result(percent, "%")
    assert register.encode(percent) == (raw,)
    assert register.decode((0x7FFF,)) == Result(None, None)


@pytest.mark.parametrize(
    ("name", "address"),
    [
        (rn.PHASE_A_ACTIVE_POWER_PERCENTAGE, 45235),
        (rn.PHASE_B_ACTIVE_POWER_PERCENTAGE, 45236),
        (rn.PHASE_C_ACTIVE_POWER_PERCENTAGE, 45237),
    ],
)
def test_phase_active_power_percentage(name: rn.RegisterName, address: int) -> None:
    """Verify PHASE_x_ACTIVE_POWER_PERCENTAGE (45235-45237) decoding and encoding."""
    register = REGISTERS[name]
    assert register.register == address
    assert register.writeable
    assert register.decode((20000,)) == Result(200.0, "%")
    assert register.encode(200.0) == (20000,)
    assert register.decode((1667,)) == Result(16.67, "%")
    assert register.decode((0x7FFF,)) == Result(None, None)


def test_feature_mask_30283_register() -> None:
    """Verify FEATURE_MASK_30283 (30283) decoding."""
    register = REGISTERS[rn.FEATURE_MASK_30283]
    assert register.decode((1 << 8,)).value == rv.FeatureMask30283.THIRD_PARTY_CONTROL
    assert register.decode((1 << 12,)).value == rv.FeatureMask30283.CURRENT_LIMITING_GRID_CONNECTION
    assert register.decode((1 << 20,)).value == rv.FeatureMask30283.THREE_PHASE_UNBALANCE_CONTROL
    assert register.decode((0xFFFFFFFF,)).value is None


def test_feature_mask_30306_register() -> None:
    """Verify FEATURE_MASK_30306 (30306) decoding."""
    register = REGISTERS[rn.FEATURE_MASK_30306]
    assert register.decode((1 << 9,)).value == rv.FeatureMask30306.BATTERY_RECHARGE
    assert register.decode((1 << 10,)).value == rv.FeatureMask30306.BATTERY_SAFETY_SELF_CHECK
    assert register.decode((1 << 15,)).value == rv.FeatureMask30306.DISCHARGE_POWER_ADJUSTMENT
    assert register.decode((0xFFFF,)).value is None


def test_feature_mask_30343_register() -> None:
    """Verify FEATURE_MASK_30343 (30343) decoding."""
    register = REGISTERS[rn.FEATURE_MASK_30343]
    assert register.decode((1 << 5,)).value == rv.FeatureMask30343.TOU_DISCHARGE_TO_GRID_AND_LOAD
    assert register.decode((0xFFFF,)).value is None


def test_emma_power_meter_registers_target() -> None:
    """The EMMA external meter registers are meter registers, not EMMA (unit 0) registers."""
    expected = {getattr(rn, name) for name in dir(rn) if name.startswith("EMMA_EXTERNAL_METER_")}
    assert len(expected) == 19
    assert set(EMMA_POWER_METER_REGISTERS) == expected

    for name, register in EMMA_POWER_METER_REGISTERS.items():
        assert register.target_device is TargetDevice.EMMA_METER, name
        assert REGISTERS[name] is register, name
        assert name not in EMMA_REGISTERS, name

    assert TargetDevice.EMMA_METER in REGISTERS[rn.MODEL_NAME].target_device


def test_no_emma_register_in_emma_meter_block() -> None:
    """No register tagged TargetDevice.EMMA overlaps 30500-30553."""
    block_start, block_end = 30500, 30554  # end is exclusive
    overlapping = [
        register.register
        for register in REGISTERS.values()
        if TargetDevice.EMMA in register.target_device
        and register.register < block_end
        and register.register + register.length > block_start
    ]
    assert not overlapping


def _decode_words(name: rn.RegisterName, words: list[int]) -> Result[object]:
    """Decode raw register words the way RegisterAwareModbusClient does."""
    register = REGISTERS[name]
    assert len(words) == register.length
    values = struct.unpack(f">{register.format}", struct.pack(f">{len(words)}H", *words))
    return register.decode(values)


@pytest.mark.parametrize(
    ("name", "words", "expected"),
    [
        (
            rn.EMMA_EXTERNAL_METER_RUNNING_STATUS,
            [0],
            Result(rv.EmmaExternalMeterRunningStatus.ONLINE, None),
        ),
        (rn.EMMA_EXTERNAL_METER_PHASE_A_VOLTAGE, [0, 22830], Result(228.3, "V")),
        (rn.EMMA_EXTERNAL_METER_ACTIVE_POWER, [0, 0], Result(0, "W")),
    ],
)
def test_emma_meter_values_read_on_ddsu666(name: rn.RegisterName, words: list[int], expected: Result[object]) -> None:
    """Values read from a DDSU666-H behind an EMMA-A02 (unit 22) decode as expected."""
    decoded = _decode_words(name, words)
    assert type(decoded.value) is type(expected.value)
    assert decoded.value == expected.value
    assert decoded.unit == expected.unit
