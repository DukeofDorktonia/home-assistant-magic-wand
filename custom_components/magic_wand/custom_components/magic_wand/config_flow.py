"""Configuration flow for Magic Wand."""

from homeassistant import config_entries

DOMAIN = "magic_wand"


class MagicWandConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle the Magic Wand setup flow."""

    async def async_step_user(self, user_input=None):
        """Set up Magic Wand from the user interface."""
        return self.async_create_entry(
            title="Magic Wand",
            data={},
        )
