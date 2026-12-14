

from lib.order_item import OrderItem


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.items = []

    def add_book(self, book, quantity):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        if book.quantity < quantity:
            raise ValueError("Not enough books in stock")

        item = OrderItem(self.customer, book, quantity)
        self.items.append(item)

        book.quantity -= quantity

    def calculate_total(self):
        total = 0

        for item in self.items:
            total += item.calculate_subtotal()

        return total

    def display_order(self):
        print(f"Order ID: {self.order_id}")
        print(f"Customer: {self.customer.name}")

        for item in self.items:
            print(
                f"{item.book.title} - "
                f"Quantity: {item.quantity} - "
                f"Subtotal: {item.calculate_subtotal()}"
            )

        print(f"Total: {self.calculate_total()}")
