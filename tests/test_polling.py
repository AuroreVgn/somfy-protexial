"""Tests for the armed/idle polling interval controller."""

from datetime import timedelta
from unittest.mock import AsyncMock, MagicMock

import pytest

from custom_components.somfy_protexial.polling import PollingController, is_armed

ARMED = {"zoneA": "on", "zoneB": "off", "zoneC": "off"}
DISARMED = {"zoneA": "off", "zoneB": "off", "zoneC": "off"}


def _store(data=None):
    store = MagicMock()
    store.async_load = AsyncMock(return_value=data)
    store.async_save = AsyncMock()
    return store


def test_is_armed():
    assert is_armed(ARMED)
    assert is_armed({"zoneC": "on"})
    assert not is_armed(DISARMED)
    assert not is_armed(None)


@pytest.mark.asyncio
async def test_defaults_when_entry_has_no_idle_value():
    polling = PollingController(_store(), {"scan_interval": 60})
    await polling.async_load()
    assert polling.get("active") == 60
    assert polling.get("idle") == 86400


@pytest.mark.asyncio
async def test_starts_with_active_interval_then_switches():
    polling = PollingController(
        _store(), {"scan_interval": 60, "idle_scan_interval": 3600}
    )
    await polling.async_load()
    assert polling.current_interval() == timedelta(seconds=60)

    polling.update_armed(DISARMED)
    assert polling.current_interval() == timedelta(seconds=3600)

    polling.update_armed(ARMED)
    assert polling.current_interval() == timedelta(seconds=60)


@pytest.mark.asyncio
async def test_zero_disables_polling():
    polling = PollingController(
        _store(), {"scan_interval": 60, "idle_scan_interval": 0}
    )
    polling.update_armed(DISARMED)
    assert polling.current_interval() is None


@pytest.mark.asyncio
async def test_legacy_store_keeps_active_value():
    polling = PollingController(_store({"value": 120}), {"scan_interval": 60})
    await polling.async_load()
    assert polling.get("active") == 120
    assert polling.get("idle") == 86400


@pytest.mark.asyncio
async def test_invalid_stored_values_fall_back_to_entry():
    polling = PollingController(
        _store({"value": "abc", "idle": 999999}),
        {"scan_interval": 30, "idle_scan_interval": 7200},
    )
    await polling.async_load()
    assert polling.get("active") == 30
    assert polling.get("idle") == 7200


@pytest.mark.asyncio
async def test_async_set_persists_and_reschedules():
    store = _store()
    polling = PollingController(store, {"scan_interval": 60})
    coordinator = MagicMock()
    coordinator.update_interval = timedelta(seconds=86400)
    coordinator.data = {"zoneA": "off"}
    polling.coordinator = coordinator
    polling.update_armed(DISARMED)

    await polling.async_set("idle", 1800)

    store.async_save.assert_awaited_once_with({"value": 60, "idle": 1800})
    assert coordinator.update_interval == timedelta(seconds=1800)
    coordinator.async_set_updated_data.assert_called_once_with(coordinator.data)


@pytest.mark.asyncio
async def test_async_set_rejects_out_of_range():
    polling = PollingController(_store(), {})
    with pytest.raises(ValueError):
        await polling.async_set("active", -1)
