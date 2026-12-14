
"""Tests for the Magic Wand trigger platform."""

from unittest.mock import Mock

import pytest

from homeassistant.const import CONF_OPTIONS
from homeassistant.helpers.trigger import TriggerConfig

from custom_components.magic_wand.trigger import (
    GESTURES,
    TRIGGERS,
    GestureDetectedTrigger,
)


@pytest.mark.parametrize("gesture", sorted(GESTURES))
@pytest.mark.asyncio
async def test_selected_gesture_fires_trigger(hass, gesture):
    """Test that each selected gesture fires its trigger."""
    config = {
        CONF_OPTIONS: {"gesture": gesture},
    }

    validated_config = await GestureDetectedTrigger.async_validate_config(
        hass, config
    )

    trigger_config = TriggerConfig(
        key="gesture_detected",
        target={},
        options=validated_config[CONF_OPTIONS],
    )

    trigger = GestureDetectedTrigger(hass, trigger_config)
    run_action = Mock()

    unsubscribe = await trigger.async_attach_runner(run_action)

    try:
        # A different gesture must not fire the trigger.
        other_gesture = next(
            item for item in sorted(GESTURES) if item != gesture
        )
        hass.bus.async_fire(
            "magic_wand_gesture",
            {"gesture": other_gesture},
        )
        await hass.async_block_till_done()

        run_action.assert_not_called()

        # The selected gesture must fire the trigger.
        hass.bus.async_fire(
            "magic_wand_gesture",
            {"gesture": gesture},
        )
        await hass.async_block_till_done()

        run_action.assert_called_once()
        assert run_action.call_args.args[0]["gesture"] == gesture

    finally:
        unsubscribe()


@pytest.mark.asyncio
async def test_trigger_platform_registers_gesture(hass):
    """Test that the gesture trigger is registered."""
    triggers = await __import__(
        "custom_components.magic_wand.trigger",
        fromlist=["async_get_triggers"],
    ).async_get_triggers(hass)

    assert "gesture_detected" in triggers
    assert triggers["gesture_detected"] is TRIGGERS["gesture_detected"]


@pytest.mark.asyncio
async def test_invalid_gesture_is_rejected(hass):
    """Test that unsupported gestures fail validation."""
    with pytest.raises(Exception):
        await GestureDetectedTrigger.async_validate_config(
            hass,
            {CONF_OPTIONS: {"gesture": "diagonal"}},
        )
