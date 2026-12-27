import unittest
from aims.cart import Cart
from aims.dvd import DVD


class TestCartLimit(unittest.TestCase):
    def test_cart_maximum_20_dvds(self):
        cart = Cart()

        for i in range(20):
            cart.add_dvd(DVD(f"DVD {i}", 10))

        self.assertEqual(len(cart.items), 20)

    def test_cart_cannot_add_more_than_20_dvds(self):
        cart = Cart()

        for i in range(21):
            cart.add_dvd(DVD(f"DVD {i}", 10))

        self.assertEqual(len(cart.items), 20)


if __name__ == "__main__":
    unittest.main()