"""Computes rolling mean and standard deviation for a sensor's reading history."""

from windowing import trailing_window

WINDOW_SIZE = 10


def compute_rolling_stats(values, window_size=WINDOW_SIZE):
    """Return a list of (mean, std) aligned 1:1 with `values`."""
    stats = []
    for i in range(len(values)):
        window = trailing_window(values, i, window_size)
        if not window:
            window = [values[i]]
        print("window ", window)
        print("values ", values)
        mean = sum(window) / len(window)
        variance = sum((v - mean) ** 2 for v in window) / len(window)
        stats.append((mean, variance ** 0.5))

    return stats
