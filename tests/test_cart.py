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
class TestCartSort(unittest.TestCase):
    def test_sort_by_title(self):
        cart = Cart()
        cart.add_dvd(DVD("Titanic", 20))
        cart.add_dvd(DVD("Avatar", 30))
        cart.add_dvd(DVD("Batman", 10))

        cart.sort_by_title()

        titles = [dvd.title for dvd in cart.items]
        self.assertEqual(titles, ["Avatar", "Batman", "Titanic"])

    def test_sort_by_cost(self):
        cart = Cart()
        cart.add_dvd(DVD("Titanic", 20))
        cart.add_dvd(DVD("Avatar", 30))
        cart.add_dvd(DVD("Batman", 10))

        cart.sort_by_cost()

        prices = [dvd.get_price() for dvd in cart.items]
        self.assertEqual(prices, [10, 20, 30])