
"""Integration tests for the Home Assistant Magic Wand."""

import pytest

from homeassistant.core import HomeAssistant
from pytest_homeassistant.common import MockConfigEntry


@pytest.mark.asyncio
async def test_sensor_change_fires_gesture_event(hass: HomeAssistant):
    """Test that a gyro sensor change fires the expected gesture event."""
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

    hass.states.async_set(gyro_x_entity, "-180")
    await hass.async_block_till_done()

    assert len(events) == 1
    assert events[0]["gesture"] == "up"
    assert events[0]["gyro_x"] == -180.0
    assert events[0]["gyro_z"] == 0.0
    assert events[0]["config_entry_id"] == entry.entry_id

    assert await hass.config_entries.async_unload(entry.entry_id)

    assert await hass.config_entries.async_setup(entry.entry_id)

    hass.states.async_set(gyro_x_entity, "-180")
    await hass.async_block_till_done()

    assert len(events) == 1
    assert events[0]["gesture"] == "up"
    assert events[0]["gyro_x"] == -180.0
    assert events[0]["gyro_z"] == 0.0
    assert events[0]["config_entry_id"] == entry.entry_id

    assert await hass.config_entries.async_unload(entry.entry_id)
