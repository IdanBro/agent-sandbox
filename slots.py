"""Half-open time intervals [start, end), in integer minutes."""


def merge(intervals):
    """Return sorted, non-overlapping intervals. Touching intervals are joined."""
    merged = []
    for start, end in sorted(intervals):
        if start >= end:
            raise ValueError(f"empty or reversed interval: {(start, end)}")
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def contains(intervals, minute):
    """Return True if any interval contains minute, else False."""
    found = False
    for start, end in intervals:
        if start >= end:
            raise ValueError(f"empty or reversed interval: {(start, end)}")
        if start <= minute < end:
            found = True
    return found
