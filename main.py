from aims.dvd import DVD
from aims.cart import Cart

cart = Cart()

cart.add_dvd(DVD("DVD 1", 19.99))
cart.add_dvd(DVD("DVD 2", 24.95))
cart.add_dvd(DVD("DVD 3", 18.95))

print(f"Total cost: {cart.total_cost():.2f} $")

cart.print_cart()
