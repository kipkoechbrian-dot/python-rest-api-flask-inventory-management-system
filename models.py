class InventoryItem:

    def __init__(self, item_id, product_name, brand, price, stock):
        self.id = item_id
        self.product_name = product_name
        self.brand = brand
        self.price = price
        self.stock = stock

    def update(self, price=None, stock=None):
        if price is not None:
            self.price = price

        if stock is not None:
            self.stock = stock

    def to_dict(self):
        return {
            "id": self.id,
            "product_name": self.product_name,
            "brand": self.brand,
            "price": self.price,
            "stock": self.stock
        }