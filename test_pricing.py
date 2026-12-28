import unittest

from src.pricing import bulk_discount


class BulkDiscountTests(unittest.TestCase):
    def test_no_discount_below_threshold(self):
        self.assertEqual(bulk_discount(100.0, 4), 100.0)

    def test_discount_at_threshold(self):
        self.assertEqual(bulk_discount(100.0, 5), 90.0)

    def test_discount_above_threshold(self):
        self.assertEqual(bulk_discount(59.99, 10), 53.99)


if __name__ == "__main__":
    unittest.main()
