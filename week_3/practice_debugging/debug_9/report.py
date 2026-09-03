"""Builds the sensor alert summary report.

Run with: python report.py
"""

from sensors import generate_readings
from anomalies import detect_anomalies, WINDOW_SIZE


def print_sensor_summary(sensor_id, values, anomaly_indices, stats):
    latest_value = values[-1]
    latest_mean, latest_std = stats[-1]

    print(f"\n[{sensor_id}]")
    print(f"  readings        = {len(values)}")
    print(f"  latest_value    = {latest_value:.3f}")
    print(f"  rolling_mean    = {latest_mean:.3f}   (window={WINDOW_SIZE})")
    print(f"  rolling_std     = {latest_std:.3f}")
    print(f"  anomalies       = {len(anomaly_indices)}")
    print(f"  alert_indices   = {anomaly_indices}")


def main():
    data = generate_readings()

    print("Sensor Alert Summary")
    print("=" * 40)

    total_anomalies = 0
    for sensor_id, values in data.items():
        anomaly_indices, stats = detect_anomalies(values)
        total_anomalies += len(anomaly_indices)
        print_sensor_summary(sensor_id, values, anomaly_indices, stats)

    print("\nOverall")
    print("-" * 40)
    print(f"  sensors monitored = {len(data)}")
    print(f"  total anomalies   = {total_anomalies}")


if __name__ == "__main__":
    main()
