
"""Triggers for the Home Assistant Magic Wand integration."""

from typing import cast, override

import probatio

from homeassistant.const import CONF_OPTIONS
from homeassistant.core import CALLBACK_TYPE, Event, HomeAssistant, callback
from homeassistant.helpers.trigger import (
    Trigger,
    TriggerActionRunner,
    TriggerConfig,
    TriggerNotTriggeredReporter,
)
from homeassistant.helpers.typing import ConfigType

EVENT_GESTURE = "magic_wand_gesture"

GESTURES = {"up", "down", "left", "right"}

CONFIG_SCHEMA = probatio.Schema(
    {
        probatio.Required(CONF_OPTIONS): probatio.Schema(
            {
                probatio.Required("gesture"): probatio.In(GESTURES),
            }
        )
    }
)


class GestureDetectedTrigger(Trigger):
    """Trigger when a selected Magic Wand gesture is detected."""

    @classmethod
    @override
    async def async_validate_config(
        cls, hass: HomeAssistant, config: ConfigType
    ) -> ConfigType:
        """Validate the trigger configuration."""
        return cast(ConfigType, CONFIG_SCHEMA(config))

    def __init__(self, hass: HomeAssistant, config: TriggerConfig) -> None:
        """Initialize the gesture trigger."""
        super().__init__(hass, config)
        assert config.options is not None
        self._gesture = config.options["gesture"]

    @override
    async def async_attach_runner(
        self,
        run_action: TriggerActionRunner,
        did_not_trigger: TriggerNotTriggeredReporter | None = None,
    ) -> CALLBACK_TYPE:
        """Listen for matching Magic Wand gesture events."""

        @callback
        def handle_event(event: Event) -> None:
            """Run the automation when the selected gesture occurs."""
            if event.data.get("gesture") != self._gesture:
                return

            run_action(
                {"gesture": self._gesture},
                f"Magic Wand {self._gesture} gesture",
            )

        return self._hass.bus.async_listen(EVENT_GESTURE, handle_event)


TRIGGERS: dict[str, type[Trigger]] = {
    "gesture_detected": GestureDetectedTrigger,
}


async def async_get_triggers(
    hass: HomeAssistant,
) -> dict[str, type[Trigger]]:
    """Return the triggers provided by the Magic Wand integration."""
    return TRIGGERS
