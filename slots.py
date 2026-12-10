"""Half-open time intervals [start, end), in integer minutes."""

import re


def parse_slot(text):
    """Parse a time range into its start and end minutes after midnight."""
    match = re.fullmatch(r"\s*([0-9]{2}):([0-9]{2})\s*-\s*([0-9]{2}):([0-9]{2})\s*", text)
    if match is None:
        raise ValueError(f"invalid slot: {text!r}")

    start_hour, start_minute, end_hour, end_minute = map(int, match.groups())
    start = start_hour * 60 + start_minute
    end = end_hour * 60 + end_minute
    if start_minute >= 60 or end_minute >= 60 or not 0 <= start < end <= 1440:
        raise ValueError(f"invalid slot: {text!r}")
    return start, end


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


def free_minutes(intervals):
    """Return the total minutes not covered between the first start and the last end."""
    ordered = sorted(intervals)
    return sum(b[0] - a[1] for a, b in zip(ordered, ordered[1:]))
