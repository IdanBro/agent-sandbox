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


def gaps(intervals, start, end):
    """Return sorted free intervals inside [start, end) not covered by `intervals`."""
    if start >= end:
        raise ValueError(f"empty or reversed window: {(start, end)}")
    free = []
    cursor = start
    for busy_start, busy_end in merge(b for b in intervals if b[1] > start and b[0] < end):
        if busy_end <= cursor:
            continue
        if busy_start >= end:
            break
        if busy_start > cursor:
            free.append((cursor, busy_start))
        cursor = max(cursor, busy_end)
    if cursor < end:
        free.append((cursor, end))
    return free
