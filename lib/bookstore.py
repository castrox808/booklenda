from lib.customer import Customer
from lib.book import Book
from lib.customer_book import CustomerBook


class Bookstore:
    def __init__(self):
        self.customers = []
        self.books = []
        self.customer_book_records = []
        self.next_customer_id = 1
        self.next_book_id = 1

    def add_customer(self, name, email):
        customer = Customer(self.next_customer_id, name, email)
        self.customers.append(customer)
        self.next_customer_id += 1
        return customer

    def add_book(self, title, author, price):
        book = Book(self.next_book_id, title, author, price)
        self.books.append(book)
        self.next_book_id += 1
        return book

    def find_customer(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    # One-to-many relationship
    def add_customer_owned_book(self, customer_id, title, author, price):
        customer = self.find_customer(customer_id)

        if customer is None:
            raise ValueError("Customer not found")

        book = Book(0, title, author, price)
        customer.add_owned_book(book)
        return book

    # Many-to-many relationship
    def select_catalogue_book(self, customer_id, book_id):
        customer = self.find_customer(customer_id)
        book = self.find_book(book_id)

        if customer is None:
            raise ValueError("Customer not found")

        if book is None:
            raise ValueError("Book not found")

        for record in self.customer_book_records:
            if record.customer == customer and record.book == book:
                raise ValueError("This customer already selected this book")

        record = CustomerBook(customer, book)
        self.customer_book_records.append(record)
        return record

    def update_book_price(self, book_id, new_price):
        book = self.find_book(book_id)

        if book is None:
            raise ValueError("Book not found")

        book.price = new_price

    def delete_book(self, book_id):
        book = self.find_book(book_id)

        if book is None:
            raise ValueError("Book not found")

        self.books.remove(book)

        self.customer_book_records = [
            record for record in self.customer_book_records
            if record.book != book
        ]