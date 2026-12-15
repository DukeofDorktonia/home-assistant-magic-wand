"""Tests for the Magic Wand configuration flow."""

from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant.common import MockConfigEntry

DOMAIN = "magic_wand"


async def test_successful_setup(hass):
    """Test successful configuration of the Magic Wand."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN,
        context={"source": config_entries.SOURCE_USER},
    )

    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            "name": "Test Magic Wand",
            "gyro_x_entity": "sensor.test_gyro_x",
            "gyro_z_entity": "sensor.test_gyro_z",
        },
    )

    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Test Magic Wand"
    assert result["data"]["gyro_x_entity"] == "sensor.test_gyro_x"
    assert result["data"]["gyro_z_entity"] == "sensor.test_gyro_z"


async def test_same_sensor_rejected(hass):
    """Test that the same sensor cannot be selected for both axes."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN,
        context={"source": config_entries.SOURCE_USER},
    )

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            "name": "Test Magic Wand",
            "gyro_x_entity": "sensor.test_gyro",
            "gyro_z_entity": "sensor.test_gyro",
        },
    )

    assert result["type"] is FlowResultType.FORM
    assert result["errors"]["base"] == "same_sensor"


async def test_duplicate_configuration_rejected(hass):
    """Test that the same sensor pair cannot be configured twice."""
    gyro_x_entity = "sensor.test_gyro_x"
    gyro_z_entity = "sensor.test_gyro_z"

    existing_entry = MockConfigEntry(
        domain=DOMAIN,
        title="Existing Magic Wand",
        unique_id=f"{gyro_x_entity}|{gyro_z_entity}",
        data={
            "name": "Existing Magic Wand",
            "gyro_x_entity": gyro_x_entity,
            "gyro_z_entity": gyro_z_entity,
        },
    )
    existing_entry.add_to_hass(hass)

    result = await hass.config_entries.flow.async_init(
        DOMAIN,
        context={"source": config_entries.SOURCE_USER},
    )

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        user_input={
            "name": "Another Magic Wand",
            "gyro_x_entity": gyro_x_entity,
            "gyro_z_entity": gyro_z_entity,
        },
    )

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
