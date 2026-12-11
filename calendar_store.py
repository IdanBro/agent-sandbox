"""Thread-safe storage for half-open time intervals."""

from threading import Lock


class Calendar:
    def __init__(self):
        self._intervals = []
        self._lock = Lock()

    def book(self, start, end):
        """Store [start, end) if it does not overlap any booking."""
        if not start < end:
            raise ValueError(f"empty or reversed interval: {(start, end)}")

        with self._lock:
            for booked_start, booked_end in self._intervals:
                if start < booked_end and booked_start < end:
                    return False
            self._intervals.append((start, end))
            return True

    def booked(self):
        """Return a sorted snapshot of the bookings."""
        with self._lock:
            return sorted(self._intervals)
