import unittest
from aims.cart import Cart
from aims.dvd import DVD


class TestDiscount(unittest.TestCase):

    def test_discount_20_percent(self):
        cart = Cart()
        cart.add_dvd(DVD("DVD 1", 100))
        self.assertEqual(cart.total_cost_with_discount(20), 80)

    def test_discount_over_100_percent(self):
        cart = Cart()
        cart.add_dvd(DVD("DVD 1", 100))
        with self.assertRaises(ValueError):
            cart.total_cost_with_discount(150)


if __name__ == "__main__":
    unittest.main()