import unittest

from slots import gaps, merge


class MergeTest(unittest.TestCase):
    def test_overlap_touch_and_gap(self):
        self.assertEqual(merge([(5, 7), (1, 3), (3, 4), (6, 9)]), [(1, 4), (5, 9)])

    def test_rejects_empty_interval(self):
        with self.assertRaises(ValueError):
            merge([(2, 2)])


class GapsTest(unittest.TestCase):
    def test_no_busy_returns_window(self):
        self.assertEqual(gaps([], 0, 10), [(0, 10)])

    def test_fully_covered(self):
        self.assertEqual(gaps([(0, 10)], 2, 8), [])
        self.assertEqual(gaps([(0, 5), (5, 10)], 0, 10), [])

    def test_unsorted_overlapping(self):
        self.assertEqual(gaps([(6, 8), (1, 4), (3, 5)], 0, 10), [(0, 1), (5, 6), (8, 10)])

    def test_clipped_to_window(self):
        self.assertEqual(gaps([(0, 3), (8, 20)], 2, 10), [(3, 8)])

    def test_outside_window_ignored(self):
        self.assertEqual(gaps([(0, 2), (10, 12), (20, 30)], 2, 10), [(2, 10)])

    def test_no_empty_intervals(self):
        self.assertEqual(gaps([(0, 2), (2, 4)], 0, 6), [(4, 6)])
        self.assertEqual(gaps([(2, 4)], 2, 6), [(4, 6)])

    def test_invalid_window(self):
        with self.assertRaises(ValueError):
            gaps([], 5, 5)
        with self.assertRaises(ValueError):
            gaps([], 6, 5)

    def test_invalid_busy_even_outside_window(self):
        for bad in [(3, 3), (4, 2), (20, 15), (-5, -5), (-2, -8)]:
            with self.assertRaises(ValueError):
                gaps([(20, 30), bad], 0, 10)

    def test_does_not_modify_input(self):
        busy = [(6, 8), (1, 4), (3, 5)]
        gaps(busy, 0, 10)
        self.assertEqual(busy, [(6, 8), (1, 4), (3, 5)])


if __name__ == "__main__":
    unittest.main()
