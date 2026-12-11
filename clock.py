"""Formatting for time slots in minutes after midnight."""


def format_slot(start, end):
    """Format integer endpoints as a time range."""
    if type(start) is not int or type(end) is not int or not 0 <= start < end <= 1440:
        raise ValueError("slot requires integer endpoints with 0 <= start < end <= 1440")

    start_hour, start_minute = divmod(start, 60)
    end_hour, end_minute = divmod(end, 60)
    return f"{start_hour:02d}:{start_minute:02d}-{end_hour:02d}:{end_minute:02d}"
