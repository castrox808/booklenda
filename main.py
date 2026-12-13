
from lib.bookstore import Bookstore
from lib.data_manager import DataManager
from cli import BookstoreCLI


def main():
    bookstore = Bookstore()
    data_manager = DataManager()

    data_manager.load_data(bookstore)

    cli = BookstoreCLI(bookstore)

    cli.run()

    data_manager.save_data(bookstore)


if __name__ == "__main__":
    main()
