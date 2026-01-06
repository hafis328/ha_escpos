from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.config_entries import ConfigEntry

from .const import DOMAIN, CONF_IP, CONF_PORT
from .printer import EscPosPrinter


async def async_setup(hass: HomeAssistant, config: dict):
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Setup ESC/POS Printer from UI config."""

    async def handle_print(call: ServiceCall):
        printer = EscPosPrinter(
            ip=entry.data[CONF_IP],
            port=entry.data.get(CONF_PORT, 9100)
        )
        printer.print_job(call.data["content"])

    hass.services.async_register(
        DOMAIN,
        "print",
        handle_print
    )

    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Unload ESC/POS Printer."""
    return True
