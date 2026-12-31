import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from fridge_rescue import band, categorize, parse  # noqa: E402


class TestFridgeRescue(unittest.TestCase):
    def test_parse_days_and_amount(self):
        items = parse(["鸡蛋 6个 1", "chicken breast 500g 2", "菠菜"])
        self.assertEqual(items[0]["name"], "鸡蛋")
        self.assertEqual(items[0]["days"], 1)
        self.assertFalse(items[0]["estimated"])
        self.assertEqual(items[1]["days"], 2)
        self.assertEqual(items[2]["cat"], "leafy")
        self.assertTrue(items[2]["estimated"])

    def test_amount_is_not_days(self):
        items = parse(["牛奶 500ml"])
        self.assertTrue(items[0]["estimated"])

    def test_bands(self):
        self.assertEqual(band(0), "red")
        self.assertEqual(band(1), "red")
        self.assertEqual(band(4), "yellow")
        self.assertEqual(band(5), "green")

    def test_categorize_bilingual(self):
        self.assertEqual(categorize("豆腐"), "protein")
        self.assertEqual(categorize("yogurt"), "dairy")
        self.assertEqual(categorize("剩米饭"), "leftover")


if __name__ == "__main__":
    unittest.main()
