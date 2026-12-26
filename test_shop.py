import unittest

import shop


class ShopTest(unittest.TestCase):
    def test_add_and_total(self):
        cart = shop.add({}, "mug")
        self.assertEqual(shop.total(cart), 12000)

    def test_unknown_item(self):
        with self.assertRaises(ValueError):
            shop.add({}, "cup")


if __name__ == "__main__":
    unittest.main()
