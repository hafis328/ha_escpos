import voluptuous as vol
from homeassistant import config_entries
from .const import DOMAIN, CONF_IP, CONF_PORT

class EscPosConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}

        if user_input is not None:
            return self.async_create_entry(
                title=f"ESC/POS Printer @ {user_input[CONF_IP]}",
                data=user_input
            )

        schema = vol.Schema({
            vol.Required(CONF_IP): str,
            vol.Optional(CONF_PORT, default=9100): int,
        })

        return self.async_show_form(
            step_id="user",
            data_schema=schema,
            errors=errors
        )

    async def async_step_import(self, user_input):
        return await self.async_step_user(user_input)

    @staticmethod
    def async_get_options_flow(config_entry):
        return EscPosOptionsFlow(config_entry)


class EscPosOptionsFlow(config_entries.OptionsFlow):
    def __init__(self, config_entry):
        self.config_entry = config_entry

    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        schema = vol.Schema({
            vol.Required(
                CONF_IP,
                default=self.config_entry.data.get(CONF_IP)
            ): str,
            vol.Required(
                CONF_PORT,
                default=self.config_entry.data.get(CONF_PORT, 9100)
            ): int,
        })

        return self.async_show_form(
            step_id="init",
            data_schema=schema
        )
