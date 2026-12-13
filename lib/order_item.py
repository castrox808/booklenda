
class OrderItem:
    def __init__(self, order, book, quantity):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        self.order = order
        self.book = book
        self.quantity = quantity

    def calculate_subtotal(self):
        return self.book.price * self.quantity
