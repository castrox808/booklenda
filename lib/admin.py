
from lib.user import User


class Admin(User):
    def __init__(self, name, email, admin_id):
        super().__init__(name, email)
        self.admin_id = admin_id

    def display_info(self):
        super().display_info()
        print(f"Admin ID: {self.admin_id}")

    def add_book(self, bookstore, book):
        bookstore.add_book(book)

