"""Tests for HuaweiSolarDevice base helpers."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any

from huawei_solar import register_names as rn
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
