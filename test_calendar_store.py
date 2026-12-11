import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from calendar_store import Calendar


class CalendarTest(unittest.TestCase):
    def test_allows_touching_intervals_and_returns_sorted_copy(self):
        calendar = Calendar()
        self.assertTrue(calendar.book(20, 30))
        self.assertTrue(calendar.book(10, 20))
        bookings = calendar.booked()
        self.assertEqual(bookings, [(10, 20), (20, 30)])
        bookings.clear()
        self.assertEqual(calendar.booked(), [(10, 20), (20, 30)])

    def test_rejects_overlaps(self):
        calendar = Calendar()
        self.assertTrue(calendar.book(10, 20))
        for start, end in [(5, 15), (15, 25), (12, 18), (5, 25), (10, 20)]:
            with self.subTest(start=start, end=end):
                self.assertFalse(calendar.book(start, end))
        self.assertEqual(calendar.booked(), [(10, 20)])

    def test_invalid_intervals_raise_value_error(self):
        calendar = Calendar()
        for start, end in [(10, 10), (20, 10)]:
            with self.subTest(start=start, end=end), self.assertRaises(ValueError):
                calendar.book(start, end)
        self.assertEqual(calendar.booked(), [])

    def test_concurrent_overlapping_bookings_have_one_winner(self):
        calendar = Calendar()
        intervals = [(start, start + 10) for start in range(8)]
        ready = Barrier(len(intervals), timeout=5)

        def book(interval):
            ready.wait()
            return calendar.book(*interval)

        with ThreadPoolExecutor(max_workers=len(intervals)) as executor:
            results = list(executor.map(book, intervals))

        winners = [interval for interval, accepted in zip(intervals, results) if accepted]
        self.assertEqual(len(winners), 1)
        self.assertEqual(calendar.booked(), winners)
