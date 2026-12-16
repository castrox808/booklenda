import json
from pathlib import Path

from lib.bookstore import Bookstore
from lib.customer import Customer
from lib.book import Book
from lib.customer_book import CustomerBook


class DataManager:
    @staticmethod
    def save(bookstore, filename):
        data = {
            "customers": [],
            "books": [],
            "customer_book_records": []
        }

        for customer in bookstore.customers:
            customer_data = {
                "customer_id": customer.customer_id,
                "name": customer.name,
                "email": customer.email,
                "owned_books": []
            }

            for book in customer.owned_books:
                customer_data["owned_books"].append({
                    "title": book.title,
                    "author": book.author,
                    "price": book.price
                })

            data["customers"].append(customer_data)

        for book in bookstore.books:
            data["books"].append({
                "book_id": book.book_id,
                "title": book.title,
                "author": book.author,
                "price": book.price
            })

        for record in bookstore.customer_book_records:
            data["customer_book_records"].append({
                "customer_id": record.customer.customer_id,
                "book_id": record.book.book_id
            })

        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    @staticmethod
    def load(filename):
        bookstore = Bookstore()
        path = Path(filename)

        if not path.exists():
            return bookstore

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        for customer_data in data["customers"]:
            customer = Customer(
                customer_data["customer_id"],
                customer_data["name"],
                customer_data["email"]
            )

            for book_data in customer_data["owned_books"]:
                book = Book(
                    0,
                    book_data["title"],
                    book_data["author"],
                    book_data["price"]
                )
                customer.add_owned_book(book)

            bookstore.customers.append(customer)

        for book_data in data["books"]:
            book = Book(
                book_data["book_id"],
                book_data["title"],
                book_data["author"],
                book_data["price"]
            )
            bookstore.books.append(book)

        for record_data in data["customer_book_records"]:
            customer = bookstore.find_customer(record_data["customer_id"])
            book = bookstore.find_book(record_data["book_id"])

            if customer is not None and book is not None:
                record = CustomerBook(customer, book)
                bookstore.customer_book_records.append(record)

        if bookstore.customers:
            bookstore.next_customer_id = max(
                customer.customer_id for customer in bookstore.customers
            ) + 1

        if bookstore.books:
            bookstore.next_book_id = max(
                book.book_id for book in bookstore.books
            ) + 1

        return bookstore
