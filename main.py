from lib.data_manager import DataManager
from cli import run_cli


def main():
    filename = "data/bookstore.json"
    bookstore = DataManager.load(filename)
    run_cli(bookstore, filename)


if __name__ == "__main__":
    main()
