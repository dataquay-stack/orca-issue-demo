import contextlib
import io
import unittest

import shop


class ShopTest(unittest.TestCase):
    def test_add_and_total(self):
        cart = shop.add({}, "mug")
        self.assertEqual(shop.total(cart), 12000)

    def test_unknown_item(self):
        with self.assertRaises(ValueError):
            shop.add({}, "cup")

    def run_list(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(shop.main(["list", *args]), 0)
        return [line.split("\t")[0] for line in out.getvalue().splitlines()]

    def test_list_keeps_default_order(self):
        self.assertEqual(self.run_list(), ["mug", "pen", "bag", "note"])

    def test_list_sort_price(self):
        self.assertEqual(
            self.run_list("--sort", "price"), ["pen", "note", "mug", "bag"]
        )
        self.assertEqual(self.run_list(), ["mug", "pen", "bag", "note"])

    def test_list_unknown_option(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(shop.main(["list", "--sort", "name"]), 2)

    def test_sold_out_item(self):
        cart = {}
        with self.assertRaisesRegex(ValueError, "품절"):
            shop.add(cart, "pen")
        self.assertEqual(cart, {})


if __name__ == "__main__":
    unittest.main()
