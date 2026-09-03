"""Generates synthetic time-series readings for a small fleet of sensors."""

import math
import random

SENSOR_IDS = ["sensor_01", "sensor_02", "sensor_03", "sensor_04", "sensor_05"]
READINGS_PER_SENSOR = 200

# A handful of deliberately injected spikes so the anomaly detector has
# something real to find: (sensor_id, index, magnitude)
INJECTED_SPIKES = [
    ("sensor_01", 45, 12.0),
    ("sensor_01", 112, -9.5),
    ("sensor_02", 80, 15.0),
    ("sensor_03", 150, 11.0),
    ("sensor_04", 30, -13.0),
    ("sensor_04", 175, 14.5),
    ("sensor_05", 60, 10.5),
]


def generate_readings(seed=7):
    """Return {sensor_id: [values...]} of realistic, slowly-drifting sensor data."""
    rng = random.Random(seed)
    spikes_by_sensor = {}
    for sensor_id, index, magnitude in INJECTED_SPIKES:
        spikes_by_sensor.setdefault(sensor_id, {})[index] = magnitude

    data = {}
    for sensor_id in SENSOR_IDS:
        base = rng.uniform(60.0, 80.0)
        drift_period = rng.uniform(80, 160)
        noise_scale = rng.uniform(0.3, 0.7)

        values = []
        for i in range(READINGS_PER_SENSOR):
            drift = 3.0 * math.sin(2 * math.pi * i / drift_period)
            noise = rng.gauss(0, noise_scale)
            value = base + drift + noise
            value += spikes_by_sensor.get(sensor_id, {}).get(i, 0.0)
            values.append(round(value, 3))

        data[sensor_id] = values

    return data
