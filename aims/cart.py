class Cart:
    def __init__(self):
        self.items = []

    def add_dvd(self, dvd):
        if len(self.items) < 20:
            self.items.append(dvd)

    def total_cost(self):
        return sum(dvd.get_price() for dvd in self.items)

    def total_cost_with_discount(self, percent):
        if percent < 0 or percent > 100:
            raise ValueError("Discount percent must be between 0 and 100")

        return self.total_cost() * (100 - percent) / 100

    def print_cart(self):
        if not self.items:
            print("The cart is empty")
            return

        for item in self.items:
            print(f"{item.title} - {item.get_price():.2f} $")
    def sort_by_title(self):
        self.items.sort(key=lambda dvd: dvd.title.lower())

    def sort_by_cost(self):
        self.items.sort(key=lambda dvd: dvd.get_price())