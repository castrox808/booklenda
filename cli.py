
from lib.data_manager import DataManager


def run_cli(bookstore, filename):
    while True:
        print("\n===== BOOKLENDA BOOKSTORE =====")
        print("1. Register customer")
        print("2. View customers")
        print("3. Add catalogue book")
        print("4. View catalogue books")
        print("5. Update book price")
        print("6. Save and exit")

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

            except ValueError as error:
                print("Error:", error)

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
            if not bookstore.books:
                print("There are no books to update.")
            else:
                for book in bookstore.books:
                    print(book.book_id, book.title, book.price)

                try:
                    book_id = int(input("Enter the book ID: "))
                    new_price = float(input("Enter the new price: "))

                    bookstore.update_book_price(book_id, new_price)

                    print("Book price updated successfully!")

                except ValueError as error:
                    print("Error:", error)

        elif choice == "6":
            DataManager.save(bookstore, filename)
            print("Information saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select from 1 to 6.")
