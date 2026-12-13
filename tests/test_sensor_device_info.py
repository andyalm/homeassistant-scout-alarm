"""Test firmware versions in Scout sensor device information."""

from unittest.mock import Mock

import pytest

from custom_components.scout_alarm.binary_sensor import ScoutDoorWindowSensor
from custom_components.scout_alarm.const import DOMAIN, SCOUT_DEVICE_TYPE_ACCESS_SENSOR
from custom_components.scout_alarm.sensor import ScoutSensor


@pytest.mark.parametrize("sensor_type", ["temperature", "humidity", "binary_sensor"])
@pytest.mark.parametrize(
    ("reported", "expected_version"),
    [
        pytest.param({"fw_version": 123}, "123", id="integer"),
        pytest.param({"fw_version": 0}, "0", id="zero"),
        pytest.param({"fw_version": "1.2.3"}, "1.2.3", id="string"),
        pytest.param({"fw_version": None}, None, id="null"),
        pytest.param({}, None, id="missing"),
    ],
)
def test_device_info_firmware_version(sensor_type, reported, expected_version):
    """Convert firmware to text while preserving absent versions and device metadata."""
    device = {
        "id": "scout-device-id",
        "name": "Scout sensor",
        "reported": {
            "manufacturer": "Scout Alarm",
            "model": "Test sensor",
            **reported,
        },
    }

    if sensor_type == "binary_sensor":
        entity = ScoutDoorWindowSensor(
            device, SCOUT_DEVICE_TYPE_ACCESS_SENSOR, Mock(), Mock()
        )
    else:
        entity = ScoutSensor(device, sensor_type, Mock(), Mock())

    assert entity.device_info == {
        "identifiers": {(DOMAIN, "scout-device-id")},
        "manufacturer": "Scout Alarm",
        "name": "Scout sensor",
        "sw_version": expected_version,
        "model": "Test sensor",
    }
