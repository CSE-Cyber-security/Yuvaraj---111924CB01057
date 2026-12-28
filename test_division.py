import unittest

from src.calculator import divide


class DivisionTests(unittest.TestCase):
    def test_divide(self):
        self.assertEqual(divide(9, 2), 4.5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            divide(9, 0)


if __name__ == "__main__":
    unittest.main()
