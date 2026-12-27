import unittest

from stats import average


class AverageTest(unittest.TestCase):
    def test_empty_list_returns_zero(self):
        self.assertEqual(average([]), 0)

    def test_non_empty_list(self):
        self.assertEqual(average([1, 2, 3]), 2)


if __name__ == "__main__":
    unittest.main()
