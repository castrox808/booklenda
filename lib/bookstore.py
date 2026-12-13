class Bookstore:
    def __init__(self):
        self.books = []
        self.customers = []
        self.orders = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def add_customer(self, customer):
        self.customers.append(customer)
        print("Customer added successfully!")

    def add_order(self, order):
        self.orders.append(order)
        order.customer.add_order(order)
        print("Order created successfully!")

    def display_books(self):
        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            book.display_info()

    def display_customers(self):
        if not self.customers:
            print("No customers registered.")
            return

        for customer in self.customers:
            customer.display_info()

    def display_orders(self):
        if not self.orders:
            print("No orders available.")
            return

        for order in self.orders:
            order.display_order()