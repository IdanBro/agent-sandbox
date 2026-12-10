import unittest

from slots import contains, merge


class MergeTest(unittest.TestCase):
    def test_overlap_touch_and_gap(self):
        self.assertEqual(merge([(5, 7), (1, 3), (3, 4), (6, 9)]), [(1, 4), (5, 9)])

    def test_rejects_empty_interval(self):
        with self.assertRaises(ValueError):
            merge([(2, 2)])


class ContainsTest(unittest.TestCase):
    def test_half_open_bounds(self):
        intervals = [(1, 3), (5, 7)]
        self.assertTrue(contains(intervals, 1))
        self.assertTrue(contains(intervals, 6))
        self.assertFalse(contains(intervals, 3))
        self.assertFalse(contains(intervals, 4))
        self.assertFalse(contains(intervals, 0))

    def test_no_intervals(self):
        self.assertFalse(contains([], 1))

    def test_rejects_empty_and_reversed(self):
        with self.assertRaises(ValueError):
            contains([(2, 2)], 2)
        with self.assertRaises(ValueError):
            contains([(1, 5), (4, 3)], 2)

    def test_does_not_modify_input(self):
        intervals = [(5, 7), (1, 3)]
        contains(intervals, 6)
        self.assertEqual(intervals, [(5, 7), (1, 3)])


if __name__ == "__main__":
    unittest.main()
