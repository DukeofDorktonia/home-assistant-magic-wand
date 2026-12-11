"""Home Assistant Magic Wand integration."""

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import Event, HomeAssistant, callback
from homeassistant.helpers.event import async_track_state_change_event

DOMAIN = "magic_wand"
EVENT_GESTURE = "magic_wand_gesture"

NEUTRAL_LIMIT = 100


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry
) -> bool:
    """Set up the Magic Wand gesture listener."""

    gyro_x_entity = entry.data["gyro_x_entity"]
    gyro_z_entity = entry.data["gyro_z_entity"]

    # Allow the first gesture to be recognized immediately.
    armed = True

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
        nonlocal armed

        x = read_axis(gyro_x_entity)
        z = read_axis(gyro_z_entity)

        if x is None or z is None:
            return

        # Rearm after both axes return to neutral.
        if abs(x) < NEUTRAL_LIMIT and abs(z) < NEUTRAL_LIMIT:
            armed = True
            return

        if not armed:
            return

        gesture = None

        if x < -170:
            gesture = "up"
        elif x > 200:
            gesture = "down"
        elif z > 200:
            gesture = "left"
        elif z < -170:
            gesture = "right"

        if gesture is not None:
            armed = False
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
    hass: HomeAssistant, entry: ConfigEntry
) -> bool:
    """Unload the Magic Wand integration."""
    return True
