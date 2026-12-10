import unittest

from slots import merge


class MergeTest(unittest.TestCase):
    def test_overlap_touch_and_gap(self):
        self.assertEqual(merge([(5, 7), (1, 3), (3, 4), (6, 9)]), [(1, 4), (5, 9)])

    def test_rejects_empty_interval(self):
        with self.assertRaises(ValueError):
            merge([(2, 2)])


if __name__ == "__main__":
    unittest.main()
