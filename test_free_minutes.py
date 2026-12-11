import unittest

from slots import free_minutes


class FreeMinutesTest(unittest.TestCase):
    def test_gap(self):
        self.assertEqual(free_minutes([(0, 10), (20, 30)]), 10)

    def test_overlapping_intervals(self):
        self.assertEqual(free_minutes([(0, 20), (10, 30)]), 0)

    def test_nested_interval_before_gap(self):
        self.assertEqual(free_minutes([(0, 30), (10, 20), (40, 50)]), 10)

    def test_empty_list(self):
        self.assertEqual(free_minutes([]), 0)

    def test_rejects_invalid_intervals(self):
        for interval in ((2, 2), (5, 1)):
            with self.subTest(interval=interval), self.assertRaises(ValueError):
                free_minutes([interval])
