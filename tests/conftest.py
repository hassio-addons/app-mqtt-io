"""What MQTT IO needs to start."""

import pytest
from pytest_homeassistant_app import Supervisor


@pytest.fixture(autouse=True)
async def mqtt(supervisor: Supervisor) -> None:
    """It needs a broker to send its messages to."""
    await supervisor.start_service("mqtt")
