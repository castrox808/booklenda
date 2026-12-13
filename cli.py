
from lib.book import Book
from lib.customer import Customer


class BookstoreCLI:
    def __init__(self, bookstore):
        self.bookstore = bookstore

    def display_menu(self):
        print("\n===== BOOKSTORE MANAGEMENT SYSTEM =====")
        print("1. View Books")
        print("2. View Customers")
        print("3. View Orders")
        print("4. Add Book")
        print("5. Register Customer")
        print("6. Exit")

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
                print("Thank you for using the bookstore system!")
                break

            else:
                print("Invalid choice. Please try again.")

