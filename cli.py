class BookstoreCLI:
    def __init__(self, bookstore):
        self.bookstore = bookstore

    def display_menu(self):
        print("\n===== BOOKSTORE MANAGEMENT SYSTEM =====")
        print("1. View Books")
        print("2. View Customers")
        print("3. View Orders")
        print("4. Add Book")
        print("5. Exit")

    def add_book(self):
        title = input("Enter book title: ")
        author = input("Enter author: ")

        try:
            price = float(input("Enter book price: "))
            quantity = int(input("Enter quantity: "))

            from lib.book import Book

            book = Book(title, author, price, quantity)
            self.bookstore.add_book(book)

        except ValueError as error:
            print(f"Error: {error}")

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
                print("Thank you for using the bookstore system!")
                break

            else:
                print("Invalid choice. Please try again.")
    def __init__(self, bookstore):
        self.bookstore = bookstore

    def display_menu(self):
        print("\n===== BOOKSTORE MANAGEMENT SYSTEM =====")
        print("1. View Books")
        print("2. View Customers")
        print("3. View Orders")
        print("4. Exit")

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
                print("Thank you for using the bookstore system!")
                break

            else:
                print("Invalid choice. Please try again.")