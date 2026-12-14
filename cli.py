
from lib.book import Book
from lib.customer import Customer
from lib.order import Order


class BookstoreCLI:
    def __init__(self, bookstore):
        self.bookstore = bookstore

    def display_menu(self):
        print("\n===== BOOKLENDA - BOOKSTORE MANAGEMENT SYSTEM =====")
        print("1. View Books")
        print("2. View Customers")
        print("3. View Orders")
        print("4. Add Book")
        print("5. Register Customer")
        print("6. Create Order")
        print("7. Update Book")
        print("8. Update Customer")
        print("9. Exit")

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author: ")

        if not title.strip() or not author.strip():
            print("Title and author cannot be empty.")
            return

        try:
            price = float(input("Enter book price: "))
            quantity = int(input("Enter quantity: "))

            book = Book(title, author, price, quantity)
            self.bookstore.add_book(book)

        except ValueError as error:
            print(f"Error: {error}")

    def register_customer(self):
        name = input("Enter customer name: ")
        email = input("Enter customer email: ")

        if not name.strip() or not email.strip():
            print("Name and email cannot be empty.")
            return

        try:
            customer_id = int(input("Enter customer ID: "))

            customer = Customer(name, email, customer_id)
            self.bookstore.add_customer(customer)

        except ValueError:
            print("Please enter a valid customer ID.")

    def create_order(self):
        if not self.bookstore.customers:
            print("Please register a customer first.")
            return

        if not self.bookstore.books:
            print("Please add books first.")
            return

        try:
            customer_id = int(input("Enter customer ID: "))

            customer = None

            for registered_customer in self.bookstore.customers:
                if registered_customer.customer_id == customer_id:
                    customer = registered_customer
                    break

            if customer is None:
                print("Customer not found.")
                return

            order_id = len(self.bookstore.orders) + 1
            order = Order(order_id, customer)

            while True:
                self.bookstore.display_books()

                book_title = input("Enter book title to order (or done): ")

                if book_title.lower() == "done":
                    break

                book = None

                for available_book in self.bookstore.books:
                    if available_book.title.lower() == book_title.lower():
                        book = available_book
                        break

                if book is None:
                    print("Book not found.")
                    continue

                try:
                    quantity = int(input("Enter quantity: "))
                    order.add_book(book, quantity)
                    print("Book added to order.")

                except ValueError as error:
                    print(f"Error: {error}")

            if order.items:
                self.bookstore.add_order(order)
                order.display_order()
            else:
                print("No books were added to the order.")

        except ValueError:
            print("Please enter a valid customer ID.")

    def update_book(self):
        title = input("Enter the title of the book to update: ")
        self.bookstore.update_book(title)

    def update_customer(self):
        try:
            customer_id = int(input("Enter customer ID to update: "))
            self.bookstore.update_customer(customer_id)

        except ValueError:
            print("Please enter a valid customer ID.")

    def run(self):
        while True:
            self.display_menu()

            choice = input("Choose an option: ")

            if choice == "1":
                self.bookstore.display_books()

            elif choice == "2":
                self.bookstore.display_customers()

            elif choice == "3":
                self.bookstore.display_orders()

            elif choice == "4":
                self.add_book()

            elif choice == "5":
                self.register_customer()

            elif choice == "6":
                self.create_order()

            elif choice == "7":
                self.update_book()

            elif choice == "8":
                self.update_customer()

            elif choice == "9":
                print("Thank you for using the bookstore system!")
                break

            else:
                print("Invalid choice. Please try again.")


