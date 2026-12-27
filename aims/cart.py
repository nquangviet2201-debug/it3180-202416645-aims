class Cart:
    def __init__(self):
        self.items = []

    def add_dvd(self, dvd):
        if len(self.items) < 20:
            self.items.append(dvd)

    def total_cost(self):
        return sum(dvd.get_price() for dvd in self.items)

    def total_cost_with_discount(self, percent):
        return self.total_cost() * percent / 100

    def print_cart(self):
        if not self.items:
            print("The cart is empty")
            return

        for item in self.items:
            print(f"{item.title} - {item.get_price():.2f} $")