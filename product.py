
class Product:
    def __init__(self, product_id, name, category,
                 unit_price, stock_quantity, reorder_level):

        self.product_id = product_id
        self.name = name
        self.category = category
        self.unit_price = float(unit_price)
        self.stock_quantity = int(stock_quantity)
        self.reorder_level = int(reorder_level)

    def is_low_stock(self):
        return self.stock_quantity <= self.reorder_level

    def display(self):
        print(
            self.product_id, self.name, self.category,
            self.unit_price, self.stock_quantity, self.reorder_level
        )
