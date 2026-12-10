import unittest
from slots import free_minutes


class T(unittest.TestCase):
    def test_gap(self):
        self.assertEqual(free_minutes([(0, 10), (20, 30)]), 10)
