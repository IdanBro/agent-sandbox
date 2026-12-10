import unittest

from slots import merge, total


class MergeTest(unittest.TestCase):
    def test_overlap_touch_and_gap(self):
        self.assertEqual(merge([(5, 7), (1, 3), (3, 4), (6, 9)]), [(1, 4), (5, 9)])

    def test_rejects_empty_interval(self):
        with self.assertRaises(ValueError):
            merge([(2, 2)])


class TotalTest(unittest.TestCase):
    def test_counts_overlaps_once_and_excludes_gaps(self):
        self.assertEqual(total([(8, 10), (3, 6), (1, 4), (2, 3), (6, 7)]), 8)

    def test_no_intervals(self):
        self.assertEqual(total([]), 0)

    def test_rejects_empty_and_reversed_intervals(self):
        for interval in [(2, 2), (4, 2)]:
            with self.subTest(interval=interval):
                with self.assertRaises(ValueError):
                    total([(1, 5), interval])


if __name__ == "__main__":
    unittest.main()
