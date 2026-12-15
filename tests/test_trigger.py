

"""Tests for the Magic Wand automation trigger."""

from unittest.mock import Mock

import pytest

from homeassistant.const import CONF_OPTIONS
from homeassistant.core import HomeAssistant
from homeassistant.helpers.trigger import TriggerConfig

from custom_components.magic_wand.trigger import (
    EVENT_GESTURE,
    GestureDetectedTrigger,
    async_get_triggers,
)


@pytest.mark.asyncio
async def test_async_get_triggers(hass: HomeAssistant):
    """Test the integration exposes its gesture trigger."""
    triggers = await async_get_triggers(hass)

    assert "gesture_detected" in triggers
    assert triggers["gesture_detected"] is GestureDetectedTrigger


@pytest.mark.asyncio
async def test_validate_config_accepts_valid_gestures(hass: HomeAssistant):
    """Test valid gesture configurations."""
    for gesture in ("up", "down", "left", "right"):
        config = {CONF_OPTIONS: {"gesture": gesture}}
        validated = await GestureDetectedTrigger.async_validate_config(
            hass, config
        )
        assert validated == config


@pytest.mark.asyncio
async def test_validate_config_rejects_invalid_gesture(hass: HomeAssistant):
    """Test invalid gesture configurations."""
    with pytest.raises(Exception):
        await GestureDetectedTrigger.async_validate_config(
            hass, {CONF_OPTIONS: {"gesture": "diagonal"}}
        )


@pytest.mark.asyncio
async def test_trigger_runs_only_for_matching_gesture(hass: HomeAssistant):
    """Test matching events run the action and other gestures are ignored."""
    config = TriggerConfig(
        key="test_up",
        options={"gesture": "up"},
    )
    trigger = GestureDetectedTrigger(hass, config)
    run_action = Mock()

    unsubscribe = await trigger.async_attach_runner(run_action)
    try:
        hass.bus.async_fire(EVENT_GESTURE, {"gesture": "down"})
        await hass.async_block_till_done()
        run_action.assert_not_called()

        hass.bus.async_fire(EVENT_GESTURE, {"gesture": "up"})
        await hass.async_block_till_done()

        run_action.assert_called_once_with(
            {"gesture": "up"},
            "Magic Wand up gesture",
        )
    finally:
        unsubscribe()


@pytest.mark.asyncio
async def test_trigger_ignores_event_without_gesture(hass: HomeAssistant):
    """Test events without a gesture are ignored."""
    trigger = GestureDetectedTrigger(
        hass,
        TriggerConfig(
            key="test_left",
            options={"gesture": "left"},
        ),
    )
    run_action = Mock()

    unsubscribe = await trigger.async_attach_runner(run_action)
    try:
        hass.bus.async_fire(EVENT_GESTURE, {})
        await hass.async_block_till_done()
        run_action.assert_not_called()
    finally:
        unsubscribe()
