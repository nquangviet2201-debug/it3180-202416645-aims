class DVD:
    def __init__(self, title, price, category="Unknown"):
        self.title = title
        self.price = price
        self.category = category

    def get_price(self):
        return self.price