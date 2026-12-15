from lib.user import User


class Customer(User):
    def __init__(self, customer_id, name, email):
        super().__init__(name, email)
        self.customer_id = customer_id
        self.owned_books = []

    def add_owned_book(self, book):
        self.owned_books.append(book)
