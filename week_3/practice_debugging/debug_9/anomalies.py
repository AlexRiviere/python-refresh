"""Flags readings that deviate significantly from their recent baseline.

Each reading is compared against the mean and standard deviation of the
trailing window of WINDOW_SIZE readings that ends at (and includes) that
reading -- i.e. the current value together with the WINDOW_SIZE - 1
readings immediately before it.
"""

from rolling import compute_rolling_stats, WINDOW_SIZE

Z_SCORE_THRESHOLD = 3.0


def detect_anomalies(values, window_size=WINDOW_SIZE, threshold=Z_SCORE_THRESHOLD):
    """Return (anomaly_indices, rolling_stats) for a single sensor's readings."""
    stats = compute_rolling_stats(values, window_size)

    anomaly_indices = []
    for i, value in enumerate(values):
        mean, std = stats[i]
        if std == 0:
            continue
        z_score = abs(value - mean) / std
        if z_score > threshold:
            anomaly_indices.append(i)

    return anomaly_indices, stats
