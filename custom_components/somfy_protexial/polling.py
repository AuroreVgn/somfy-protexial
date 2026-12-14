"""Polling interval management for Somfy Protexial.

Two intervals are maintained:
- ``active``: used while at least one zone is armed (default 60s).
- ``idle``: used while the alarm is fully disarmed (default 15 min), to limit
  the number of requests sent to the control panel and save its batteries.

The coordinator interval is switched after every status refresh depending on
the armed state reported by the control panel.
"""

from __future__ import annotations

from datetime import timedelta
import logging
from typing import Any, Literal

from homeassistant.const import CONF_SCAN_INTERVAL

from .const import (
    CONF_IDLE_SCAN_INTERVAL,
    DEFAULT_IDLE_SCAN_INTERVAL,
    DEFAULT_SCAN_INTERVAL,
    MAX_SCAN_INTERVAL,
)

_LOGGER = logging.getLogger(__name__)

IntervalKind = Literal["active", "idle"]

# Store keys. "value" is kept for the active interval for backward
# compatibility with stores written by previous releases.
_STORE_KEYS: dict[str, str] = {"active": "value", "idle": "idle"}

ZONE_KEYS = ("zoneA", "zoneB", "zoneC")


def _valid_interval(value: Any) -> int | None:
    """Return value as an int interval if valid, else None."""
    if isinstance(value, bool):
        return None
    try:
        interval = int(value)
    except (TypeError, ValueError):
        return None
    if not 0 <= interval <= MAX_SCAN_INTERVAL:
        return None
    return interval


def is_armed(status: dict[str, Any] | None) -> bool:
    """Return True if at least one zone is armed."""
    if not status:
        return False
    return any(status.get(zone) == "on" for zone in ZONE_KEYS)


class PollingController:
    """Hold armed/idle polling intervals and apply them to a coordinator."""

    def __init__(self, store, entry_data: dict[str, Any]) -> None:
        self._store = store
        active = _valid_interval(entry_data.get(CONF_SCAN_INTERVAL))
        idle = _valid_interval(entry_data.get(CONF_IDLE_SCAN_INTERVAL))
        self.intervals: dict[str, int] = {
            "active": DEFAULT_SCAN_INTERVAL if active is None else active,
            "idle": DEFAULT_IDLE_SCAN_INTERVAL if idle is None else idle,
        }
        # Assume armed until the first status is known, so that a fresh start
        # never waits for the (long) idle interval before the next poll.
        self.armed = True
        self.coordinator = None

    async def async_load(self) -> None:
        """Load stored runtime values, falling back to config entry values."""
        stored = await self._store.async_load()
        if isinstance(stored, dict):
            for kind, key in _STORE_KEYS.items():
                value = _valid_interval(stored.get(key))
                if value is not None:
                    self.intervals[kind] = value
        elif stored is not None:
            # Very old format: the raw active interval value.
            value = _valid_interval(stored)
            if value is not None:
                self.intervals["active"] = value

    def get(self, kind: IntervalKind) -> int:
        return self.intervals[kind]

    def current_interval(self) -> timedelta | None:
        """Return the interval matching the current armed state (None = off)."""
        seconds = self.intervals["active" if self.armed else "idle"]
        return None if seconds == 0 else timedelta(seconds=seconds)

    def update_armed(self, status: dict[str, Any] | None) -> None:
        """Update the armed state from a status dict."""
        armed = is_armed(status)
        if armed != self.armed:
            _LOGGER.debug(
                "Alarm %s: switching polling interval to %s",
                "armed" if armed else "disarmed",
                self.intervals["active" if armed else "idle"],
            )
        self.armed = armed

    def apply(self) -> None:
        """Apply the current interval to the coordinator and reschedule."""
        coordinator = self.coordinator
        if coordinator is None:
            return
        interval = self.current_interval()
        if coordinator.update_interval == interval:
            return
        coordinator.update_interval = interval
        if coordinator.data is not None:
            # Reschedule the next refresh with the new interval.
            coordinator.async_set_updated_data(coordinator.data)

    async def async_set(self, kind: IntervalKind, seconds: int) -> None:
        """Change an interval, persist it and apply it."""
        value = _valid_interval(seconds)
        if value is None:
            raise ValueError(
                f"Refresh interval must be between 0 and {MAX_SCAN_INTERVAL} seconds"
            )
        self.intervals[kind] = value
        await self._store.async_save(
            {key: self.intervals[k] for k, key in _STORE_KEYS.items()}
        )
        self.apply()
