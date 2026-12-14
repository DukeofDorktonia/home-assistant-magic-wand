
"""Integration tests for the Home Assistant Magic Wand."""

import pytest

from homeassistant.core import HomeAssistant
from pytest_homeassistant.common import MockConfigEntry


@pytest.mark.asyncio
async def test_sensor_change_fires_gesture_event(hass: HomeAssistant):
    """Test gesture events and listener cleanup across unload/reload."""
    gyro_x_entity = "sensor.test_gyro_x"
    gyro_z_entity = "sensor.test_gyro_z"

    hass.states.async_set(gyro_x_entity, "0")
    hass.states.async_set(gyro_z_entity, "0")
    await hass.async_block_till_done()

    entry = MockConfigEntry(
        domain="magic_wand",
        title="Test Magic Wand",
        data={
            "name": "Test Magic Wand",
            "gyro_x_entity": gyro_x_entity,
            "gyro_z_entity": gyro_z_entity,
        },
    )
    entry.add_to_hass(hass)

    events = []
    hass.bus.async_listen(
        "magic_wand_gesture",
        lambda event: events.append(event.data),
    )

    assert await hass.config_entries.async_setup(entry.entry_id)

    # A strong negative X reading should trigger an up gesture.
    hass.states.async_set(gyro_x_entity, "-180")
    await hass.async_block_till_done()

    assert len(events) == 1
    assert events[0]["gesture"] == "up"
    assert events[0]["gyro_x"] == -180.0
    assert events[0]["gyro_z"] == 0.0
    assert events[0]["config_entry_id"] == entry.entry_id

    # Unloading should remove the integration's sensor listener.
    assert await hass.config_entries.async_unload(entry.entry_id)

    # Reload the integration; it should listen for sensor changes again.
    assert await hass.config_entries.async_setup(entry.entry_id)

    # Move back to neutral, then make a new gesture.
    hass.states.async_set(gyro_x_entity, "0")
    await hass.async_block_till_done()

    hass.states.async_set(gyro_x_entity, "210")
    await hass.async_block_till_done()

    # The reloaded integration should emit exactly one new down event.
    assert len(events) == 2
    assert events[1]["gesture"] == "down"
    assert events[1]["gyro_x"] == 210.0
    assert events[1]["gyro_z"] == 0.0
    assert events[1]["config_entry_id"] == entry.entry_id

    # Clean up the integration after the test.
    assert await hass.config_entries.async_unload(entry.entry_id)
