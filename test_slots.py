import unittest

from slots import longest, merge, parse_slot


class ParseSlotTest(unittest.TestCase):
    def test_parses_minutes_after_midnight(self):
        self.assertEqual(parse_slot("09:30-10:00"), (570, 600))

    def test_allows_whitespace(self):
        self.assertEqual(parse_slot(" \t09:30 \t-\n 10:00 \n"), (570, 600))

    def test_allows_full_day(self):
        self.assertEqual(parse_slot("00:00-24:00"), (0, 1440))

    def test_rejects_empty_interval_at_midnight(self):
        with self.assertRaises(ValueError):
            parse_slot("00:00-00:00")

    def test_rejects_reversed_interval_ending_at_midnight(self):
        with self.assertRaises(ValueError):
            parse_slot("09:00-00:00")

    def test_rejects_invalid_text(self):
        for text in (
            "", "09:30", "09:30–10:00", "09: 30-10:00", "09:30-10:00 extra",
            "9:30-10:00", "09:3-10:00", "09:30-010:00", "09:30-10:000",
            "０9:30-10:00", "09:30-10:٠٠",
            "09:60-11:00", "09:30-10:60", "24:00-25:00", "24:01-25:00",
            "09:30-24:01", "09:30-25:00", "09:30-09:30", "10:00-09:30",
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_slot(text)


class MergeTest(unittest.TestCase):
    def test_overlap_touch_and_gap(self):
        self.assertEqual(merge([(5, 7), (1, 3), (3, 4), (6, 9)]), [(1, 4), (5, 9)])

    def test_rejects_empty_interval(self):
        with self.assertRaises(ValueError):
            merge([(2, 2)])


class LongestTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(longest([]), 0)

    def test_picks_longest_block(self):
        self.assertEqual(longest([(0, 10), (20, 50), (60, 65)]), 30)

    def test_merges_overlapping_and_touching_intervals(self):
        self.assertEqual(longest([(20, 30), (0, 10), (10, 15), (12, 20), (40, 60)]), 30)

    def test_rejects_empty_interval(self):
        with self.assertRaises(ValueError):
            longest([(2, 2)])


if __name__ == "__main__":
    unittest.main()
