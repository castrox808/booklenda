from lib.bookstore import Bookstore
from cli import BookstoreCLI


def main():
    bookstore = Bookstore()

    cli = BookstoreCLI(bookstore)
    cli.run()


if __name__ == "__main__":
    main()