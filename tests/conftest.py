
"""Pytest configuration for Magic Wand tests."""

import shutil
from pathlib import Path

import pytest

pytest_plugins = ["pytest_homeassistant_custom_component"]


@pytest.fixture
def hass_config_dir(tmp_path: Path) -> str:
    """Provide a test config containing the Magic Wand integration."""
    repo_root = Path(__file__).resolve().parent.parent
    source = repo_root / "custom_components"
    destination = tmp_path / "custom_components"

    shutil.copytree(source, destination)
    return str(tmp_path)


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Allow tests to load custom Home Assistant integrations."""
    yield
