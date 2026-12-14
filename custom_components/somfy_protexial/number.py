"""Number platform for Somfy Protexial controls."""

from __future__ import annotations

import logging

from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory, UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import API, DEVICE_INFO, DOMAIN, MAX_SCAN_INTERVAL, POLLING
from .polling import IntervalKind, PollingController
from .somfy_exception import SomfyException

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up number entities."""
    data = hass.data[DOMAIN][entry.entry_id]
    api = data[API]
    entities: list[NumberEntity] = [
        SomfyRefreshIntervalNumber(
            polling=data[POLLING],
            entry=entry,
            device_info=data[DEVICE_INFO],
            kind=kind,
        )
        for kind in ("active", "idle")
    ]

    if api.installer_username and api.installer_password:
        try:
            settings = await api.get_general_settings()
            if api.general_setting_supported("tempoentree"):
                entities.append(
                    SomfyEntryDelayNumber(
                        api=api,
                        device_info=data[DEVICE_INFO],
                        entry_id=entry.entry_id,
                        initial_value=settings.get("tempoentree", "30"),
                    )
                )
        except SomfyException as ex:
            _LOGGER.warning("Unable to load Somfy entry delay setting: %s", ex)

    async_add_entities(entities)


class SomfyRefreshIntervalNumber(NumberEntity):
    """Control one of the coordinator automatic refresh intervals.

    ``kind="active"`` is used while the alarm is armed, ``kind="idle"`` while
    it is fully disarmed.
    """

    _attr_has_entity_name = True
    _attr_entity_category = EntityCategory.CONFIG
    _attr_native_min_value = 0
    _attr_native_max_value = MAX_SCAN_INTERVAL
    _attr_native_step = 1
    _attr_native_unit_of_measurement = UnitOfTime.SECONDS
    _attr_mode = NumberMode.BOX
    _attr_should_poll = False

    def __init__(
        self,
        polling: PollingController,
        entry: ConfigEntry,
        device_info,
        kind: IntervalKind,
    ) -> None:
        self._polling = polling
        self._kind = kind
        self._attr_device_info = device_info
        if kind == "active":
            # Keep the historical unique_id so the existing entity is preserved.
            self._attr_unique_id = f"{entry.entry_id}_refresh_interval"
            self._attr_translation_key = "refresh_interval"
            self._attr_icon = "mdi:timer-refresh-outline"
        else:
            self._attr_unique_id = f"{entry.entry_id}_refresh_interval_idle"
            self._attr_translation_key = "refresh_interval_idle"
            self._attr_icon = "mdi:timer-sand"

    @property
    def native_value(self) -> int:
        return self._polling.get(self._kind)

    async def async_set_native_value(self, value: float) -> None:
        await self._polling.async_set(self._kind, int(value))
        self.async_write_ha_state()


class SomfyEntryDelayNumber(NumberEntity):
    """Installer entry delay (tempoentree) in seconds."""

    _attr_has_entity_name = True
    _attr_translation_key = "entry_delay"
    _attr_icon = "mdi:timer-lock-outline"
    _attr_entity_category = EntityCategory.CONFIG
    _attr_native_min_value = 1
    _attr_native_max_value = 60
    _attr_native_step = 1
    _attr_native_unit_of_measurement = UnitOfTime.SECONDS
    _attr_mode = NumberMode.BOX
    _attr_should_poll = False

    def __init__(self, api, device_info, entry_id: str, initial_value: str) -> None:
        self._api = api
        self._attr_unique_id = f"{entry_id}_general_tempoentree"
        self._attr_device_info = device_info
        try:
            self._attr_native_value = int(initial_value)
        except (TypeError, ValueError):
            self._attr_native_value = 30

    async def async_set_native_value(self, value: float) -> None:
        delay = int(value)
        if delay < 1 or delay > 60:
            raise ValueError("Entry delay must be between 1 and 60 seconds")
        await self._api.update_general_settings({"tempoentree": str(delay)})
        self._attr_native_value = delay
        self.async_write_ha_state()
