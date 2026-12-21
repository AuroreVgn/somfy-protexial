import logging
import re
from typing import Any
from urllib.parse import urlparse

from homeassistant import config_entries
from homeassistant.const import (
    CONF_PASSWORD,
    CONF_SCAN_INTERVAL,
    CONF_URL,
    CONF_USERNAME,
)
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers import aiohttp_client, config_validation as cv
from homeassistant.helpers.selector import (
    NumberSelector,
    NumberSelectorConfig,
    NumberSelectorMode,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)
import voluptuous as vol

from .const import (
    ALL_ZONES,
    CONF_API_TYPE,
    CONF_ARM_CODE,
    CONF_ARM_CODE_REQUIRED,
    CONF_CODE,
    CONF_CODES,
    CONF_ENABLE_OPENING_SENSORS,
    CONF_HOME_ZONES,
    CONF_IDLE_SCAN_INTERVAL,
    CONF_INSTALLER_PASSWORD,
    CONF_INSTALLER_USERNAME,
    CONF_NIGHT_ZONES,
    CONF_SW_VERSION,
    DEFAULT_ENABLE_OPENING_SENSORS,
    DEFAULT_IDLE_SCAN_INTERVAL,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
    MAX_SCAN_INTERVAL,
    Zone,
)
from .protexial import SomfyProtexial
from .somfy_exception import SomfyAuthError, SomfyException

_LOGGER = logging.getLogger(__name__)


class ProtexialConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1
    MINOR_VERSION = 3

    def __init__(self) -> None:
        super().__init__()
        self.url = None
        self.api_type = None
        self.protexial = None
        self.code = None
        self.username = None
        self.password = None
        self.codes = None
        self.version = None
        self.installer_username = None
        self.installer_password = None

    async def async_step_user(self, user_input):
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")

        errors = {}
        if user_input is not None:
            parts = urlparse(user_input[CONF_URL].strip())
            self.url = f"{parts.scheme}://{parts.netloc}"
            session = aiohttp_client.async_create_clientsession(self.hass)
            self.protexial = SomfyProtexial(session, self.url)
            try:
                self.api_type = await self.protexial.guess_and_set_api_type()
                challenge = await self.protexial.get_challenge()
                if self.protexial.api.requires_admin():
                    return await self.async_step_admin_login(None, challenge)
                return await self.async_step_login(None, challenge)
            except Exception as e:
                _LOGGER.exception(e)
                errors["base"] = "connection"

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({vol.Required(CONF_URL): cv.string}),
            errors=errors,
        )

    async def async_step_admin_login(self, user_input, challenge=None):
        errors = {}
        if user_input is not None:
            self.code = user_input[CONF_CODE]
            self.username = "a"
            self.password = user_input[CONF_PASSWORD]

            try:
                self.codes = await self.protexial.get_challenge_card(
                    self.username, self.password, self.code
                )
                self.version = await self.protexial.get_version()
                await self.protexial.logout()

                return await self.async_step_user_login(None)
            except Exception as e:
                _LOGGER.error(e)
                errors["base"] = "auth"

        if challenge is None:
            challenge = await self.protexial.get_challenge()

        return self.async_show_form(
            step_id="admin_login",
            description_placeholders={"challenge": challenge},
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_PASSWORD): cv.string,
                    vol.Required(CONF_CODE): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    ),
                }
            ),
            errors=errors,
        )

    async def async_step_user_login(self, user_input, challenge=None):
        errors = {}
        if user_input is not None:
            self.username = "u"
            self.password = user_input[CONF_PASSWORD]

            try:
                self.protexial.set_credentials(self.username, self.password, self.codes)
                await self.protexial.init()
                return await self.async_step_config(None)
            except Exception as e:
                _LOGGER.error(e)
                errors["base"] = "auth"

            if challenge is None:
                challenge = await self.protexial.get_challenge()

        return self.async_show_form(
            step_id="user_login",
            description_placeholders={"challenge": challenge},
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_PASSWORD): cv.string,
                }
            ),
            errors=errors,
        )

    async def async_step_login(self, user_input, challenge=None):
        errors = {}
        if user_input is not None:
            self.code = user_input[CONF_CODE]
            self.username = user_input[CONF_USERNAME]
            self.password = user_input[CONF_PASSWORD]

            try:
                self.codes = await self.protexial.get_challenge_card(
                    self.username, self.password, self.code
                )
                self.version = await self.protexial.get_version()

                return await self.async_step_config(None)
            except Exception as e:
                _LOGGER.error(e)
                errors["base"] = "auth"

        if challenge is None:
            challenge = await self.protexial.get_challenge()

        return self.async_show_form(
            step_id="login",
            description_placeholders={"challenge": challenge},
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_USERNAME, default="u"): cv.string,
                    vol.Required(CONF_PASSWORD): cv.string,
                    vol.Required(CONF_CODE): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    ),
                }
            ),
            errors=errors,
        )

    async def async_step_config(self, user_input):
        errors = {}
        if user_input is not None:
            self.installer_username = (
                user_input.get(CONF_INSTALLER_USERNAME) or ""
            ).strip() or None
            self.installer_password = user_input.get(CONF_INSTALLER_PASSWORD) or None
            arm_code = (
                user_input[CONF_ARM_CODE] if CONF_ARM_CODE in user_input else None
            )

            if arm_code is not None and not re.match("^[0-9]{4}$", str(arm_code)):
                errors["base"] = "arm_code"
            elif (
                user_input[CONF_NIGHT_ZONES] != str(Zone.NONE.value)
                and user_input[CONF_NIGHT_ZONES] == user_input[CONF_HOME_ZONES]
            ):
                errors["base"] = "same_zones"
            else:
                night_zones = int(user_input[CONF_NIGHT_ZONES])
                home_zones = int(user_input[CONF_HOME_ZONES])
                return self.async_create_entry(
                    title=self.url,
                    data={
                        CONF_URL: self.url,
                        CONF_API_TYPE: self.api_type,
                        CONF_USERNAME: self.username,
                        CONF_PASSWORD: self.password,
                        CONF_CODES: self.codes,
                        CONF_INSTALLER_USERNAME: self.installer_username,
                        CONF_INSTALLER_PASSWORD: self.installer_password,
                        CONF_NIGHT_ZONES: night_zones,
                        CONF_HOME_ZONES: home_zones,
                        CONF_ARM_CODE: arm_code,
                        CONF_ARM_CODE_REQUIRED: user_input[CONF_ARM_CODE_REQUIRED],
                        CONF_ENABLE_OPENING_SENSORS: user_input[
                            CONF_ENABLE_OPENING_SENSORS
                        ],
                        CONF_SCAN_INTERVAL: user_input.get(
                            CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL
                        ),
                        CONF_IDLE_SCAN_INTERVAL: user_input.get(
                            CONF_IDLE_SCAN_INTERVAL, DEFAULT_IDLE_SCAN_INTERVAL
                        ),
                        CONF_SW_VERSION: self.version,
                    },
                )

        return self.async_show_form(
            step_id="config",
            errors=errors,
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_NIGHT_ZONES,
                        default=str(Zone.NONE.value),
                    ): SelectSelector(
                        SelectSelectorConfig(
                            options=ALL_ZONES,
                            mode=SelectSelectorMode.DROPDOWN,
                            translation_key="zones",
                        )
                    ),
                    vol.Required(
                        CONF_HOME_ZONES,
                        default=str(Zone.NONE.value),
                    ): SelectSelector(
                        SelectSelectorConfig(
                            options=ALL_ZONES,
                            mode=SelectSelectorMode.DROPDOWN,
                            translation_key="zones",
                        )
                    ),
                    vol.Optional(CONF_ARM_CODE): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    ),
                    vol.Required(CONF_ARM_CODE_REQUIRED, default=True): cv.boolean,
                    vol.Required(
                        CONF_ENABLE_OPENING_SENSORS,
                        default=DEFAULT_ENABLE_OPENING_SENSORS,
                    ): cv.boolean,
                    vol.Optional(CONF_INSTALLER_USERNAME, default="i"): cv.string,
                    vol.Optional(CONF_INSTALLER_PASSWORD): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    ),
                    # Optional (with default) rather than Required: the HA
                    # frontend reserves an empty hint line under required
                    # number inputs, which adds extra spacing in the form.
                    vol.Optional(
                        CONF_SCAN_INTERVAL, default=DEFAULT_SCAN_INTERVAL
                    ): NumberSelector(
                        NumberSelectorConfig(
                            mode=NumberSelectorMode.BOX,
                            min=0,
                            max=MAX_SCAN_INTERVAL,
                            step=1,
                        )
                    ),
                    vol.Optional(
                        CONF_IDLE_SCAN_INTERVAL, default=DEFAULT_IDLE_SCAN_INTERVAL
                    ): NumberSelector(
                        NumberSelectorConfig(
                            mode=NumberSelectorMode.BOX,
                            min=0,
                            max=MAX_SCAN_INTERVAL,
                            step=1,
                        )
                    ),
                }
            ),
        )

    async def async_step_reauth(self, entry_data: dict[str, Any]) -> FlowResult:
        """Start reauthentication without discarding the existing configuration."""
        self._reauth_entry = self.hass.config_entries.async_get_entry(
            self.context["entry_id"]
        )
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        """Validate a replacement password before updating the entry."""
        errors: dict[str, str] = {}
        entry = self._reauth_entry
        if user_input is not None:
            new_password = user_input[CONF_PASSWORD]
            session = aiohttp_client.async_create_clientsession(self.hass)
            client = SomfyProtexial(
                session=session,
                url=entry.data[CONF_URL],
                api_type=entry.data[CONF_API_TYPE],
                username=entry.data[CONF_USERNAME],
                password=new_password,
                codes=entry.data[CONF_CODES],
                installer_username=entry.data.get(CONF_INSTALLER_USERNAME),
                installer_password=entry.data.get(CONF_INSTALLER_PASSWORD),
            )
            try:
                await client.init()
            except SomfyAuthError:
                errors["base"] = "auth"
            except (SomfyException, OSError):
                errors["base"] = "connection"
            else:
                try:
                    await client.logout()
                except SomfyException:
                    _LOGGER.debug("Logout after successful reauthentication failed")
                return self.async_update_reload_and_abort(
                    entry,
                    data_updates={CONF_PASSWORD: new_password},
                )

        return self.async_show_form(
            step_id="reauth_confirm",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_PASSWORD): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    )
                }
            ),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> config_entries.OptionsFlow:
        """Create the options flow."""
        return ProtexialOptionsFlowHandler(config_entry)


class ProtexialOptionsFlowHandler(config_entries.OptionsFlow):
    """Handle options flow."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        """Store config entry for options flow."""
        self._config_entry = config_entry

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        errors = {}
        if user_input is not None:
            installer_username = (
                user_input.get(CONF_INSTALLER_USERNAME) or ""
            ).strip() or None
            installer_password = user_input.get(
                CONF_INSTALLER_PASSWORD
            ) or self._config_entry.data.get(CONF_INSTALLER_PASSWORD)
            arm_code = (
                user_input[CONF_ARM_CODE] if CONF_ARM_CODE in user_input else None
            )

            if arm_code is not None and not re.match("^[0-9]{4}$", str(arm_code)):
                errors["base"] = "arm_code"
            elif (
                user_input[CONF_NIGHT_ZONES] != str(Zone.NONE.value)
                and user_input[CONF_NIGHT_ZONES] == user_input[CONF_HOME_ZONES]
            ):
                errors["base"] = "same_zones"
            else:
                night_zones = int(user_input[CONF_NIGHT_ZONES])
                home_zones = int(user_input[CONF_HOME_ZONES])
                newData = {
                    CONF_URL: self._config_entry.data[CONF_URL],
                    CONF_API_TYPE: self._config_entry.data[CONF_API_TYPE],
                    CONF_USERNAME: self._config_entry.data[CONF_USERNAME],
                    CONF_PASSWORD: self._config_entry.data[CONF_PASSWORD],
                    CONF_CODES: self._config_entry.data[CONF_CODES],
                    CONF_INSTALLER_USERNAME: installer_username,
                    CONF_INSTALLER_PASSWORD: installer_password,
                    CONF_NIGHT_ZONES: night_zones,
                    CONF_HOME_ZONES: home_zones,
                    CONF_ARM_CODE: arm_code,
                    CONF_ARM_CODE_REQUIRED: user_input[CONF_ARM_CODE_REQUIRED],
                    CONF_ENABLE_OPENING_SENSORS: user_input[
                            CONF_ENABLE_OPENING_SENSORS
                        ],
                    # Keep the original setup values for backward compatibility.
                    # Runtime changes are managed by the refresh interval entities.
                    CONF_SCAN_INTERVAL: self._config_entry.data.get(
                        CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL
                    ),
                    CONF_IDLE_SCAN_INTERVAL: self._config_entry.data.get(
                        CONF_IDLE_SCAN_INTERVAL, DEFAULT_IDLE_SCAN_INTERVAL
                    ),
                    CONF_SW_VERSION: self._config_entry.data[CONF_SW_VERSION],
                }
                self.hass.config_entries.async_update_entry(
                    self._config_entry, data=newData, options=self._config_entry.options
                )
                return self.async_create_entry(title="", data={})

        current_night_zones = str(self._config_entry.data[CONF_NIGHT_ZONES])
        current_home_zones = str(self._config_entry.data[CONF_HOME_ZONES])

        return self.async_show_form(
            step_id="init",
            errors=errors,
            data_schema=vol.Schema(
                {
                    vol.Required(
                        CONF_NIGHT_ZONES,
                        default=current_night_zones,
                    ): SelectSelector(
                        SelectSelectorConfig(
                            options=ALL_ZONES,
                            mode=SelectSelectorMode.DROPDOWN,
                            translation_key="zones",
                        )
                    ),
                    vol.Required(
                        CONF_HOME_ZONES,
                        default=current_home_zones,
                    ): SelectSelector(
                        SelectSelectorConfig(
                            options=ALL_ZONES,
                            mode=SelectSelectorMode.DROPDOWN,
                            translation_key="zones",
                        )
                    ),
                    vol.Optional(CONF_ARM_CODE): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    ),
                    vol.Required(
                        CONF_ARM_CODE_REQUIRED,
                        default=self._config_entry.data.get(
                            CONF_ARM_CODE_REQUIRED, True
                        ),
                    ): cv.boolean,
                    vol.Required(
                        CONF_ENABLE_OPENING_SENSORS,
                        default=self._config_entry.data.get(
                            CONF_ENABLE_OPENING_SENSORS,
                            DEFAULT_ENABLE_OPENING_SENSORS,
                        ),
                    ): cv.boolean,
                    vol.Optional(
                        CONF_INSTALLER_USERNAME,
                        default=self._config_entry.data.get(CONF_INSTALLER_USERNAME)
                        or "i",
                    ): cv.string,
                    vol.Optional(CONF_INSTALLER_PASSWORD): TextSelector(
                        TextSelectorConfig(type=TextSelectorType.PASSWORD)
                    ),
                }
            ),
        )
