class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.order_items = []

    def add_item(self, book, quantity):
        item = OrderItem(book, quantity)
        self.order_items.append(item)

    def get_total(self):
        total = 0

        for item in self.order_items:
            total += item.get_total()

        return total


from lib.order_item import OrderItem
