from lib.data_manager import DataManager


def run_cli(bookstore, filename):
    while True:
        print("\n===== BOOKSTORE MANAGEMENT SYSTEM =====")
        print("1. Register customer")
        print("2. View customers")
        print("3. Add catalogue book")
        print("4. View catalogue books")
        print("5. Register a customer's personal book")
        print("6. Select a catalogue book for a customer")
        print("7. View a customer's books")
        print("8. Update a book price")
        print("9. Delete a catalogue book")
        print("10. Save and exit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                name = input("Customer name: ")
                email = input("Customer email: ")
                customer = bookstore.add_customer(name, email)
                print("Customer added. ID:", customer.customer_id)

            elif choice == "2":
                for customer in bookstore.customers:
                    print(customer.customer_id, customer.name, customer.email)

            elif choice == "3":
                title = input("Book title: ")
                author = input("Book author: ")
                price = float(input("Book price: "))
                book = bookstore.add_book(title, author, price)
                print("Book added. ID:", book.book_id)

            elif choice == "4":
                for book in bookstore.books:
                    print(book.book_id, book.title, book.author, book.price)

            elif choice == "5":
                customer_id = int(input("Customer ID: "))
                title = input("Book title: ")
                author = input("Book author: ")
                price = float(input("Book price: "))

                bookstore.add_customer_owned_book(
                    customer_id, title, author, price
                )

                print("Personal book registered.")

            elif choice == "6":
                customer_id = int(input("Customer ID: "))
                book_id = int(input("Catalogue book ID: "))
                bookstore.select_catalogue_book(customer_id, book_id)
                print("Book selected.")

            elif choice == "7":
                customer_id = int(input("Customer ID: "))
                customer = bookstore.find_customer(customer_id)

                if customer is None:
                    print("Customer not found.")
                else:
                    print("Personally registered books:")

                    for book in customer.owned_books:
                        print(book.title, "-", book.author)

                    print("Selected catalogue books:")

                    for record in bookstore.customer_book_records:
                        if record.customer == customer:
                            print(record.book.title, "-", record.book.author)

            elif choice == "8":
                book_id = int(input("Catalogue book ID: "))
                new_price = float(input("New price: "))
                bookstore.update_book_price(book_id, new_price)
                print("Price updated.")

            elif choice == "9":
                book_id = int(input("Catalogue book ID: "))
                bookstore.delete_book(book_id)
                print("Book deleted.")

            elif choice == "10":
                DataManager.save(bookstore, filename)
                print("Data saved. Goodbye!")
                break

            else:
                print("Please choose a number from the menu.")

            if choice != "10":
                DataManager.save(bookstore, filename)

        except ValueError as error:
            print("Error:", error)

        except OSError as error:
            print("Could not save the data:", error)
