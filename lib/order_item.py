
class OrderItem:
    def __init__(self, customer, book, quantity):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        self.customer = customer
        self.book = book
        self.quantity = quantity

        customer.order_items.append(self)
        book.order_items.append(self)

    def calculate_subtotal(self):
        return self.book.price * self.quantity

