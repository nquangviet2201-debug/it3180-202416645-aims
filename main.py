from aims.search import search_by_title, search_by_category
from aims.dvd import DVD
from aims.cart import Cart

cart = Cart()

cart.add_dvd(DVD("DVD 1", 19.99, "Action"))
cart.add_dvd(DVD("DVD 2", 24.95, "Comedy"))
cart.add_dvd(DVD("DVD 3", 18.95, "Action"))

print(f"Total cost: {cart.total_cost():.2f} $")

cart.print_cart()

results = search_by_title(cart.items, "DVD 1")

print("\nSearch results by title:")
for dvd in results:
    print(dvd.title)

results = search_by_category(cart.items, "Action")

print("\nSearch results by category:")
for dvd in results:
    print(dvd.title)