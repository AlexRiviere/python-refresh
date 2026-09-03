class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


PRODUCTS = {
    "mug": Product("Ceramic Mug", 12.00),
    "notebook": Product("Notebook", 8.50),
    "pen": Product("Gel Pen", 2.25),
    "backpack": Product("Backpack", 45.00),
}


def get_product(product_id):
    return PRODUCTS[product_id]
