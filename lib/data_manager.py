
import json
import os

from lib.book import Book
from lib.customer import Customer
from lib.order import Order
from lib.order_item import OrderItem


class DataManager:
    def __init__(self, filename="data/bookstore.json"):
        self.filename = filename

    def save_data(self, bookstore):
        data = {
            "books": [],
            "customers": [],
            "orders": []
        }

        for book in bookstore.books:
            data["books"].append({
                "title": book.title,
                "author": book.author,
                "price": book.price,
                "quantity": book.quantity
            })

        for customer in bookstore.customers:
            data["customers"].append({
                "name": customer.name,
                "email": customer.email,
                "customer_id": customer.customer_id
            })

        for order in bookstore.orders:
            order_data = {
                "order_id": order.order_id,
                "customer_id": order.customer.customer_id,
                "items": []
            }

            for item in order.items:
                book_id = bookstore.books.index(item.book) + 1

                order_data["items"].append({
                    "book_id": book_id,
                    "quantity": item.quantity
                })

            data["orders"].append(order_data)

        folder = os.path.dirname(self.filename)

        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully!")

    def load_data(self, bookstore):
        if not os.path.exists(self.filename):
            return

        with open(self.filename, "r") as file:
            data = json.load(file)

        bookstore.books = []
        bookstore.customers = []
        bookstore.orders = []

        for book_data in data["books"]:
            book = Book(
                book_data["title"],
                book_data["author"],
                book_data["price"],
                book_data["quantity"]
            )

            bookstore.books.append(book)

        for customer_data in data["customers"]:
            customer = Customer(
                customer_data["name"],
                customer_data["email"],
                customer_data["customer_id"]
            )

            bookstore.customers.append(customer)

        for order_data in data["orders"]:
            customer = None

            for registered_customer in bookstore.customers:
                if registered_customer.customer_id == order_data["customer_id"]:
                    customer = registered_customer
                    break

            if customer is None:
                continue

            order = Order(order_data["order_id"], customer)

            for item_data in order_data["items"]:
                book_index = item_data["book_id"] - 1

                if 0 <= book_index < len(bookstore.books):
                    book = bookstore.books[book_index]

                    item = OrderItem(
                        customer,
                        book,
                        item_data["quantity"]
                    )

                    order.items.append(item)

            bookstore.orders.append(order)
            customer.add_order(order)

        print("Data loaded successfully!")
