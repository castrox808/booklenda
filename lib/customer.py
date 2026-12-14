
from lib.user import User


class Customer(User):
    def __init__(self, name, email, customer_id):
        super().__init__(name, email)
        self.customer_id = customer_id
        self.orders = []
        self.order_items = []

    def display_info(self):
        super().display_info()
        print(f"Customer ID: {self.customer_id}")

    def add_order(self, order):
        self.orders.append(order)

        for item in order.items:
            self.order_items.append(item)

