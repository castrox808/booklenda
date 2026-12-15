
from lib.data_manager import DataManager


def run_cli(bookstore, filename):
    while True:
        print("\n===== BOOKLENDA BOOKSTORE =====")
        print("1. Register customer")
        print("2. View customers")
        print("3. Add catalogue book")
        print("4. View catalogue books")
        print("5. Save and exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            email = input("Enter customer email: ")

            customer = bookstore.add_customer(name, email)

            print("Customer registered successfully!")
            print("Customer ID:", customer.customer_id)

        elif choice == "2":
            if not bookstore.customers:
                print("No customers registered yet.")
            else:
                for customer in bookstore.customers:
                    print(
                        customer.customer_id,
                        customer.name,
                        customer.email
                    )

        elif choice == "3":
            title = input("Enter book title: ")
            author = input("Enter book author: ")

            try:
                price = float(input("Enter book price: "))
                book = bookstore.add_book(title, author, price)

                print("Book added successfully!")
                print("Book ID:", book.book_id)

            except ValueError:
                print("Please enter a valid price.")

        elif choice == "4":
            if not bookstore.books:
                print("No books available in the catalogue.")
            else:
                for book in bookstore.books:
                    print(
                        book.book_id,
                        book.title,
                        book.author,
                        book.price
                    )

        elif choice == "5":
            DataManager.save(bookstore, filename)
            print("Information saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")

