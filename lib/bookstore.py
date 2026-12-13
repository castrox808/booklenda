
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

    def update_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                new_title = input("Enter new title: ")
                new_author = input("Enter new author: ")

                if not new_title.strip() or not new_author.strip():
                    print("Title and author cannot be empty.")
                    return

                try:
                    new_price = float(input("Enter new price: "))
                    new_quantity = int(input("Enter new quantity: "))

                    book.title = new_title
                    book.author = new_author
                    book.price = new_price
                    book.quantity = new_quantity

                    print("Book updated successfully!")

                except ValueError as error:
                    print(f"Error: {error}")

                return

        print("Book not found.")

    def update_customer(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                new_name = input("Enter new customer name: ")
                new_email = input("Enter new customer email: ")

                if not new_name.strip() or not new_email.strip():
                    print("Name and email cannot be empty.")
                    return

                customer.name = new_name
                customer.email = new_email

                print("Customer updated successfully!")
                return

        print("Customer not found.")
