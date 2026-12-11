import unittest

from clock import format_slot
from slots import parse_slot


class FormatSlotTest(unittest.TestCase):
    def test_formats_and_round_trips_valid_slots(self):
        for endpoints, expected in (
            ((5, 65), "00:05-01:05"),
            ((570, 600), "09:30-10:00"),
            ((0, 1440), "00:00-24:00"),
            ((1439, 1440), "23:59-24:00"),
        ):
            with self.subTest(endpoints=endpoints):
                formatted = format_slot(*endpoints)
                self.assertEqual(formatted, expected)
                self.assertEqual(parse_slot(formatted), endpoints)

    def test_rejects_invalid_endpoints(self):
        for endpoints in (
            (-1, 60), (0, 1441), (1440, 1441), (0, 0), (600, 570),
            (0.0, 60), (0, 60.5), (False, 60), (0, True), ("0", 60), (0, None),
        ):
            with self.subTest(endpoints=endpoints), self.assertRaises(ValueError):
                format_slot(*endpoints)
