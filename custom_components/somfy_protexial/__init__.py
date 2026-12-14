"""
Somfy Protexial
"""

from datetime import timedelta
import logging
import time

from homeassistant.components.alarm_control_panel import AlarmControlPanelEntityFeature
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    CONF_PASSWORD,
    CONF_URL,
    CONF_USERNAME,
    EVENT_HOMEASSISTANT_STOP,
    Platform,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed, ConfigEntryNotReady
from homeassistant.helpers import (
    aiohttp_client,
    config_validation as cv,
    device_registry as dr,
)
from homeassistant.helpers.device_registry import CONNECTION_NETWORK_MAC
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.storage import Store
from homeassistant.helpers.typing import ConfigType
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .const import (
    API,
    CONF_API_TYPE,
    CONF_CODES,
    CONF_HOME_ZONES,
    CONF_INSTALLER_PASSWORD,
    CONF_INSTALLER_USERNAME,
    CONF_MODES,
    CONF_NIGHT_ZONES,
    CONF_SW_VERSION,
    COORDINATOR,
    DEVICE_INFO,
    DOMAIN,
    POLLING,
    REFRESH_ELEMENTS,
    ApiType,
    Zone,
)
from .polling import PollingController
from .protexial import SomfyProtexial
from .somfy_exception import SomfyAuthError, SomfyException

_LOGGER = logging.getLogger(__name__)

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

SCAN_INTERVAL = timedelta(seconds=20)

PLATFORMS = [
    Platform.ALARM_CONTROL_PANEL,
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
    Platform.COVER,
    Platform.LIGHT,
    Platform.NUMBER,
    Platform.SELECT,
    Platform.SENSOR,
    Platform.SWITCH,
]


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    if hass.data.get(DOMAIN) is None:
        hass.data.setdefault(DOMAIN, {})

    session = aiohttp_client.async_create_clientsession(hass)

    protexial = SomfyProtexial(
        session=session,
        url=entry.data.get(CONF_URL),
        api_type=entry.data.get(CONF_API_TYPE),
        username=entry.data.get(CONF_USERNAME),
        password=entry.data.get(CONF_PASSWORD),
        codes=entry.data.get(CONF_CODES),
        installer_username=entry.data.get(CONF_INSTALLER_USERNAME),
        installer_password=entry.data.get(CONF_INSTALLER_PASSWORD),
    )

    try:
        await protexial.init()
    except SomfyAuthError as err:
        raise ConfigEntryAuthFailed("Somfy authentication failed") from err
    except (SomfyException, OSError) as err:
        raise ConfigEntryNotReady("Somfy control panel unavailable") from err

    last_status = None
    last_elements = []
    last_journal = []
    last_journal_refresh = 0.0

    # The config-entry values are only the initial/default values. Once the
    # refresh interval entities have been used, their dedicated Store values
    # are the single source of truth across reloads and Home Assistant
    # restarts.
    refresh_interval_store = Store(
        hass, 1, f"{DOMAIN}.{entry.entry_id}.refresh_interval"
    )
    polling = PollingController(refresh_interval_store, entry.data)
    await polling.async_load()

    async def _refresh_elements():
        """Refresh and update the shared elements cache."""
        nonlocal last_elements
        last_elements = await protexial.get_elements()
        return last_elements

    async def _get_status():
        nonlocal last_status, last_elements, last_journal, last_journal_refresh
        try:
            st = await protexial.get_status()
            current_status = {
                "zoneA": st.zoneA,
                "zoneB": st.zoneB,
                "zoneC": st.zoneC,
                "battery": st.battery,
                "radio": st.radio,
                "door": st.door,
                "alarm": st.alarm,
                "box": st.box,
                "gsm": st.gsm,
                "recgsm": st.recgsm,
                "opegsm": st.opegsm,
                "camera": st.camera,
            }
            _LOGGER.debug("new status: %s - old: %s", current_status, last_status)

            # Poll often while armed, rarely while disarmed (battery saving).
            # The coordinator schedules the next refresh after this method
            # returns, so the new interval applies to the next poll.
            polling.update_armed(current_status)
            coordinator.update_interval = polling.current_interval()

            status_changed = current_status != last_status
            door_open = current_status.get("door") != "ok"

            if status_changed or door_open:
                if status_changed:
                    _LOGGER.info(
                        "Status changed: %s - old: %s", current_status, last_status
                    )
                last_status = current_status
                await _refresh_elements()

            # The event journal is useful but does not need to be fetched at
            # every normal status refresh. Refresh it at most every 5 minutes
            # and keep the last known-good value if the journal page fails.
            now_monotonic = time.monotonic()
            if not last_journal or now_monotonic - last_journal_refresh >= 300:
                try:
                    last_journal = await protexial.get_event_journal(limit=10)
                    last_journal_refresh = now_monotonic
                except Exception as journal_err:
                    _LOGGER.warning(
                        "Unable to refresh Somfy event journal; keeping previous data: %s",
                        journal_err,
                    )
                    # Avoid hammering an unsupported/temporarily unavailable
                    # page on every coordinator refresh.
                    last_journal_refresh = now_monotonic

            status_dict = {
                **current_status,
                "elements": last_elements,
                "event_journal": last_journal,
                "last_sync": dt_util.utcnow(),
            }
            return status_dict
        except SomfyAuthError as err:
            raise ConfigEntryAuthFailed("Somfy authentication failed") from err
        except Exception as err:
            raise UpdateFailed(f"Error communicating with API: {err}")

    coordinator = DataUpdateCoordinator(
        hass,
        _LOGGER,
        name="Somfy Protexial status update",
        update_method=_get_status,
        update_interval=polling.current_interval(),
    )
    polling.coordinator = coordinator

    device_registry = dr.async_get(hass)
    device_registry.async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(DOMAIN, "centrale")},
        connections={(CONNECTION_NETWORK_MAC, entry.data.get(CONF_URL))},
        manufacturer="Somfy",
        name="Somfy Protexial",
        model="Protexial",
        sw_version=entry.data.get(
            CONF_SW_VERSION,
        ),
    )

    device_info = DeviceInfo(
        identifiers={(DOMAIN, "centrale")},
        connections={(CONNECTION_NETWORK_MAC, entry.data.get(CONF_URL))},
        name="Somfy Protexial",
        manufacturer="Somfy",
        model="Protexial",
        sw_version=entry.data.get(
            CONF_SW_VERSION,
        ),
    )

    hass.data[DOMAIN][entry.entry_id] = {
        API: protexial,
        COORDINATOR: coordinator,
        DEVICE_INFO: device_info,
        REFRESH_ELEMENTS: _refresh_elements,
        POLLING: polling,
    }

    entry.async_on_unload(entry.add_update_listener(async_reload_entry))

    await coordinator.async_config_entry_first_refresh()

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    async def _logout_on_ha_stop(event):
        """Release the Somfy session while HA's event loop is still running."""
        _LOGGER.debug("HA stopping: requesting Somfy session logout")
        try:
            await protexial.logout()
        except Exception:
            # A failed logout must never prevent Home Assistant from stopping.
            _LOGGER.exception("Somfy logout failed during HA shutdown")
        else:
            _LOGGER.info("Somfy logout completed during HA shutdown")

    # Unlike disabling/reloading the config entry, a full HA shutdown does
    # not necessarily call async_unload_entry. Release the session explicitly.
    # Remove the listener automatically if this config entry is unloaded.
    entry.async_on_unload(
        hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, _logout_on_ha_stop)
    )

    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Stop entity consumers before releasing the Somfy HTTP session."""
    data = hass.data[DOMAIN][entry.entry_id]
    api = data[API]
    coordinator = data[COORDINATOR]

    # Prevent new scheduled refreshes during teardown. Platform unloading
    # removes entity listeners; the API lock serializes any in-flight request
    # with the final logout.
    previous_interval = coordinator.update_interval
    coordinator.update_interval = None
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if not unload_ok:
        coordinator.update_interval = previous_interval
        _LOGGER.warning("Somfy platform unload failed; keeping config entry loaded")
        return False

    try:
        await api.logout()
    except Exception:
        # Do not claim a successful unload while the remote session may remain
        # occupied. The log distinguishes a failed HTTP logout from cleanup.
        _LOGGER.exception("Somfy logout failed while unloading config entry")
    else:
        _LOGGER.debug("Somfy logout completed during config entry unload")
    hass.data[DOMAIN].pop(entry.entry_id)
    return True


async def async_migrate_entry(hass: HomeAssistant, config_entry: ConfigEntry):
    """Migrate old entry."""
    _LOGGER.debug("Migrating from version %s", config_entry.version)

    if config_entry.version == 1:
        applyMigration = False
        new = None
        if config_entry.minor_version < 2:
            new = {**config_entry.data}
            new[CONF_API_TYPE] = ApiType.PROTEXIAL
            applyMigration = True

        if config_entry.minor_version < 3:
            new = {**config_entry.data} if new is None else new

            currentModes = config_entry.data[CONF_MODES]
            hasNightMode = any(
                m == AlarmControlPanelEntityFeature.ARM_NIGHT for m in currentModes
            )
            hasHomeMode = any(
                m == AlarmControlPanelEntityFeature.ARM_HOME for m in currentModes
            )

            new[CONF_NIGHT_ZONES] = (
                Zone.A.value + Zone.B.value if hasNightMode else Zone.NONE.value
            )
            new[CONF_HOME_ZONES] = Zone.A.value if hasHomeMode else Zone.NONE.value
            del new[CONF_MODES]
            applyMigration = True

        if applyMigration:
            hass.config_entries.async_update_entry(
                config_entry, data=new, minor_version=3, version=1
            )
            _LOGGER.debug(
                "Migration to version %s.%s successful",
                config_entry.version,
                config_entry.minor_version,
            )
    return True


async def async_reload_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Handle an options update."""
    await hass.config_entries.async_reload(entry.entry_id)
