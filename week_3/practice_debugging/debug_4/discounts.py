DISCOUNT_CODES = {
    "SAVE10": 0.10,
    "SAVE20": 0.20,
}


class LineItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.price = product.price

    @property
    def line_total(self):
        return round(self.price * self.quantity, 2)


def apply_discount(line_items, code):
    rate = DISCOUNT_CODES.get(code, 0.0)
    discounted = []
    for item in line_items:
        new_item = LineItem(item.product, item.quantity)
        new_item.price = round(item.product.price * (1 - rate), 2)
        discounted.append(new_item)
    return discounted
