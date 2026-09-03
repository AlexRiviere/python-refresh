from catalog import get_product
from discounts import LineItem, apply_discount

TAX_RATE = 0.08


class Cart:
    def __init__(self):
        self.line_items = []
        self.discount_code = None

    def add_item(self, product_id, quantity=1):
        product = get_product(product_id)
        self.line_items.append(LineItem(product, quantity))

    def apply_code(self, code):
        self.discount_code = code

    def checkout(self):
        if self.discount_code:
            priced_items = apply_discount(self.line_items, self.discount_code)
        else:
            priced_items = self.line_items

        subtotal = sum(item.line_total for item in priced_items)
        # tax = sum(item.line_total for item in self.line_items) * TAX_RATE
        tax = sum(item.line_total for item in priced_items) * TAX_RATE # i wrote this code
        total = subtotal + tax

        return {
            "subtotal": round(subtotal, 2),
            "tax": round(tax, 2),
            "total": round(total, 2),
        }
