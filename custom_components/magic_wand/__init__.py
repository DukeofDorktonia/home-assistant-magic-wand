
"""Home Assistant Magic Wand integration."""

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.helpers.event import async_track_state_change_event

from .gesture import GestureRecognizer

DOMAIN = "magic_wand"
EVENT_GESTURE = "magic_wand_gesture"

type MagicWandConfigEntry = ConfigEntry[GestureRecognizer]


async def async_setup_entry(
    hass: HomeAssistant, entry: MagicWandConfigEntry
) -> bool:
    """Set up the Magic Wand gesture listener."""

    gyro_x_entity = entry.data["gyro_x_entity"]
    gyro_z_entity = entry.data["gyro_z_entity"]

    entry.runtime_data = GestureRecognizer()
    recognizer = entry.runtime_data

    @callback
    def read_axis(entity_id: str) -> float | None:
        """Read a numeric sensor value."""
        state = hass.states.get(entity_id)
        if state is None:
            return None

        try:
            return float(state.state)
        except (ValueError, TypeError):
            return None

    @callback
    def handle_sensor_change(event: Event) -> None:
        """Recognize gestures from gyro sensor readings."""
        x = read_axis(gyro_x_entity)
        z = read_axis(gyro_z_entity)

        gesture = recognizer.recognize(x, z)
        if gesture is None:
            return

        hass.bus.async_fire(
            EVENT_GESTURE,
            {
                "gesture": gesture,
                "gyro_x": x,
                "gyro_z": z,
                "config_entry_id": entry.entry_id,
            },
        )

    entry.async_on_unload(
        async_track_state_change_event(
            hass,
            [gyro_x_entity, gyro_z_entity],
            handle_sensor_change,
        )
    )

    return True


async def async_unload_entry(
    hass: HomeAssistant, entry: MagicWandConfigEntry
) -> bool:
    """Unload the Magic Wand integration."""
    return True
