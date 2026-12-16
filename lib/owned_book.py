
class OwnedBook:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

        if price < 0:
            raise ValueError("Price cannot be negative")
