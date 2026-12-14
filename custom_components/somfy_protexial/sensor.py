# Sensors (GSM + zones from elements)
import logging
from typing import Iterable

from homeassistant.components.sensor import (
    RestoreSensor,
    SensorEntity,
    SensorEntityDescription,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import API, COORDINATOR, DEVICE_INFO, DOMAIN, SENSORS

_LOGGER = logging.getLogger(__name__)


# ---------- Utils ----------
def _collect_zone_options(elements: Iterable[dict]) -> list[str]:
    """Build an enum options list from actually observed zones."""
    zones = {e.get("zone", "") for e in (elements or []) if e.get("zone")}
    # keep stable order: SYS first, then alpha
    ordered = ["SYS"] + sorted(z for z in zones if z != "SYS")
    return ordered or ["SYS"]


def _find_element_by_code(elements: list[dict], code: str) -> dict | None:
    """Find an element dict by its 'code' field."""
    for e in elements or []:
        if e.get("code") == code:
            return e
    return None


# ---------- Setup ----------
async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the sensor platform (GSM sensors + optional per-element zone sensor)."""
    coordinator = hass.data[DOMAIN][config_entry.entry_id][COORDINATOR]
    device_info = hass.data[DOMAIN][config_entry.entry_id][DEVICE_INFO]

    entities: list[SensorEntity] = []

    # 1) Predefined sensors in SENSORS (GSM provider, signal, etc.)
    for sensor in SENSORS:
        description = SensorEntityDescription(
            key=sensor["id"],
            translation_key=sensor["translation_key"],
            device_class=sensor.get("device_class"),
            icon=sensor.get("icon"),
            entity_category=sensor.get("entity_category"),
            suggested_display_precision=sensor.get("suggested_display_precision"),
        )
        entity_class = (
            ProtexialLastSyncSensor if sensor["id"] == "last_sync" else ProtexialSensor
        )
        entities.append(entity_class(device_info, coordinator, description))

    # 2) Per-element zone sensors (ENUM) from u_plistelmt.htm (kept commented by design)
    # The optional per-element zone sensors remain disabled.

    # for el in elements:
    #     # Create a unique 'zone' sensor per element
    #     code = el.get("code")
    #     name = el.get("name")
    #     label = el.get("label")
    #     if not code:
    #         continue
    #     entities.append(
    #         SomfyElementZoneSensor(
    #             element_code=code,
    #             element_label=label or "",
    #             element_name=name or "",
    #             device_info=device_info,
    #             coordinator=coordinator,
    #             options=zone_options,
    #         )
    #     )

    # Read-only user event journal (10 most recent events).
    entities.append(
        ProtexialEventJournalSensor(
            device_info=device_info,
            coordinator=coordinator,
        )
    )

    # Date/time stored in the centrale is available only through the
    # installer general-settings page, so expose this sensor only when
    # installer credentials are configured.
    protexial = hass.data[DOMAIN][config_entry.entry_id][API]
    if protexial.installer_username and protexial.installer_password:
        entities.append(
            ProtexialCentraleDateTimeSensor(
                hass=hass,
                entry_id=config_entry.entry_id,
                device_info=device_info,
            )
        )

    if entities:
        async_add_entities(entities)
    else:
        _LOGGER.debug("No sensors to add (SENSORS + zones).")


# ---------- Existing sensors (GSM, etc.) ----------
class ProtexialSensor(CoordinatorEntity, SensorEntity):
    """Representation of a translated Protexial sensor."""

    _attr_has_entity_name = True

    def __init__(
        self,
        device_info,
        coordinator,
        description: SensorEntityDescription,
    ) -> None:
        """Initialize the entity from its native description."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_translation_key = description.translation_key
        self._attr_unique_id = f"{DOMAIN}_{description.key}"
        self._attr_device_info = device_info
        self._native_value = None

    @property
    def native_value(self):
        """Return the native value exposed to Home Assistant."""
        return self._native_value

    def _handle_coordinator_update(self) -> None:
        """Handle updated coordinator data."""
        value = (self.coordinator.data or {}).get(self.entity_description.key)

        if self.entity_description.key == "recgsm" and value is not None:
            try:
                normalized = str(value).strip().lower()
                if normalized.startswith("k"):
                    normalized = normalized[1:]
                if normalized == "missing":
                    self._native_value = "missing"
                else:
                    self._native_value = int(normalized)
            except (ValueError, TypeError):
                _LOGGER.warning(
                    "Unexpected GSM signal value '%s' for sensor '%s'",
                    value,
                    self.entity_description.key,
                )
                self._native_value = None
        elif self.entity_description.key == "opegsm" and value is not None:
            self._native_value = str(value).replace('"', "").strip()
        else:
            self._native_value = value

        self.async_write_ha_state()


class ProtexialLastSyncSensor(CoordinatorEntity, RestoreSensor):
    """Timestamp of the last successful synchronization with the centrale."""

    _attr_has_entity_name = True

    def __init__(
        self,
        device_info,
        coordinator,
        description: SensorEntityDescription,
    ) -> None:
        """Initialize the last synchronization sensor."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_translation_key = description.translation_key
        self._attr_unique_id = f"{DOMAIN}_{description.key}"
        self._attr_device_info = device_info
        self._native_value = None

    @property
    def native_value(self):
        """Return the timestamp of the last successful synchronization."""
        return self._native_value

    async def async_added_to_hass(self) -> None:
        """Restore the previous timestamp when no current value is available."""
        await super().async_added_to_hass()

        # The coordinator performs its first refresh before entities are
        # created. Prefer that fresh value when available.
        current_value = (self.coordinator.data or {}).get(self.entity_description.key)
        if current_value is not None:
            self._native_value = current_value
            return

        # If startup did not provide a value, keep the last value stored by
        # Home Assistant instead of exposing an unnecessary ``unknown``.
        if (last_sensor_data := await self.async_get_last_sensor_data()) is not None:
            self._native_value = last_sensor_data.native_value

    def _handle_coordinator_update(self) -> None:
        """Update the timestamp after each successful coordinator refresh."""
        value = (self.coordinator.data or {}).get(self.entity_description.key)
        if value is not None:
            self._native_value = value
        self.async_write_ha_state()


class ProtexialEventJournalSensor(CoordinatorEntity, SensorEntity):
    """Expose the 10 most recent events from the Somfy user journal."""

    _attr_has_entity_name = True
    _attr_translation_key = "event_journal"
    _attr_icon = "mdi:clipboard-text-clock-outline"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, device_info, coordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{DOMAIN}_event_journal"
        self._attr_device_info = device_info
        self._native_value = None
        self._events: list[dict] = []

    async def async_added_to_hass(self) -> None:
        """Initialize from the coordinator's first refresh."""
        await super().async_added_to_hass()
        self._handle_coordinator_update()

    @property
    def native_value(self):
        """Return a compact representation of the latest event."""
        return self._native_value

    @property
    def extra_state_attributes(self):
        """Expose the 10 most recent journal entries."""
        return {"events": self._events}

    def _handle_coordinator_update(self) -> None:
        events = (self.coordinator.data or {}).get("event_journal") or []
        self._events = list(events[:10])
        if self._events:
            latest = self._events[0]
            self._native_value = (
                f"{latest.get('date', '')} {latest.get('time', '')} - "
                f"{latest.get('event', '')}"
            ).strip(" -")
        else:
            self._native_value = None
        self.async_write_ha_state()


class ProtexialCentraleDateTimeSensor(RestoreSensor):
    """Last date/time read directly from the Somfy centrale."""

    _attr_has_entity_name = True
    _attr_translation_key = "centrale_datetime"
    _attr_icon = "mdi:clipboard-text-clock"
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, hass, entry_id: str, device_info) -> None:
        """Initialize the centrale date/time sensor."""
        self._hass_ref = hass
        self._entry_id = entry_id
        self._attr_unique_id = f"{DOMAIN}_centrale_datetime"
        self._attr_device_info = device_info
        self._native_value = None

    @property
    def native_value(self):
        """Return the last date/time read from the centrale."""
        return self._native_value

    async def async_added_to_hass(self) -> None:
        """Restore the previous reading and listen for fresh button reads."""
        await super().async_added_to_hass()

        current = self.hass.data[DOMAIN][self._entry_id].get("centrale_datetime")
        if current:
            self._native_value = current
        else:
            last_state = await self.async_get_last_state()
            if last_state is not None and last_state.state not in (
                "unknown",
                "unavailable",
            ):
                self._native_value = last_state.state

        self.async_on_remove(
            async_dispatcher_connect(
                self.hass,
                f"{DOMAIN}_{self._entry_id}_centrale_datetime_updated",
                self._handle_centrale_datetime_update,
            )
        )

    async def _handle_centrale_datetime_update(self) -> None:
        """Update the sensor after the read button gets a fresh value."""
        self._native_value = self.hass.data[DOMAIN][self._entry_id].get(
            "centrale_datetime"
        )
        self.async_write_ha_state()


# ---------- Per-element zone sensors (commented) ----------
# class SomfyElementZoneSensor(CoordinatorEntity, SensorEntity):
#     """ENUM zone sensor based on u_plistelmt.htm for a given element."""
#
#     _attr_device_class = SensorDeviceClass.ENUM
#
#     def __init__(
#         self,
#         element_code: str,
#         element_label: str,
#         element_name: str,
#         device_info,
#         coordinator,
#         options: list[str],
#     ):
#         """Build the per-element zone sensor."""
#         super().__init__(coordinator)
#         self._code = element_code
#         self._label = element_label
#         self._name_part = element_name
#         self._attr_name = f"{element_label} - {element_name} (zone)".strip(" -")
#         self._attr_unique_id = f"{DOMAIN}_element_zone_{element_code}"
#         self._attr_device_info = device_info
#         self._attr_options = options
#         self._native_value = None  # updated on refresh
#
#     @property
#     def native_value(self):
#         """Return the current zone value."""
#         return self._native_value
#
#     def _handle_coordinator_update(self) -> None:
#         """Pick up the current zone from coordinator.data['elements']."""
#         payload = self.coordinator.data or {}
#         elements = payload.get("elements", [])
#         el = _find_element_by_code(elements, self._code)
#         new_zone = el.get("zone") if el else None
#
#         # If a new value shows up, add it to options
#         if new_zone and isinstance(self._attr_options, list) and new_zone not in self._attr_options:
#             self._attr_options = self._attr_options + [new_zone]
#
#         self._native_value = new_zone
#         self.async_write_ha_state()
