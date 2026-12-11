"""Configuration flow for Magic Wand."""

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.helpers import selector

DOMAIN = "magic_wand"


class MagicWandConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle the Magic Wand setup flow."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Show the initial setup form."""
        if user_input is not None:
            return self.async_create_entry(
                title=user_input["name"],
                data=user_input,
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(
                        "name", default="Magic Wand"
                    ): str,
                    vol.Required("gyro_x_entity"): selector.EntitySelector(
                        selector.EntitySelectorConfig(
                            domain="sensor"
                        )
                    ),
                    vol.Required("gyro_z_entity"): selector.EntitySelector(
                        selector.EntitySelectorConfig(
                            domain="sensor"
                        )
                    ),
                }
            ),
        )

                data=user_input,
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required("name", default="Magic Wand"): str,
                }
            ),
        )
