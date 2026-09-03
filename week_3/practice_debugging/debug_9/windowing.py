"""Shared helper for extracting trailing windows from a reading history."""


def trailing_window(values, end_index, size):
    """Return the `size` most recent values up to and including `values[end_index]`.

    If fewer than `size` readings exist yet, the window is truncated to
    whatever history is available.
    """
    # len values is 12 [0, 1, 2, [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    # 12 - 10 = 2
    start = max(0, end_index - size + 1)
    return values[start:end_index + 1]
