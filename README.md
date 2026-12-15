
# Booklenda - Bookstore Management System

## Project Overview

Booklenda is a beginner-friendly Python command-line application for managing customers and books in a bookstore.

## Features

1. Register customers.
2. View registered customers.
3. Add books to the catalogue.
4. View catalogue books.
5. Update book prices.
6. Save information before exiting.

## Object-Oriented Programming

## Object-Oriented Programming Concepts

### 1. Encapsulation
Encapsulation is implemented in the Book class in `lib/book.py`. I used the `@property` and `@price.setter` decorators to control how the book's price is accessed and updated. The setter checks whether the new price is negative and raises a `ValueError` if it is. This prevents invalid prices from being stored.

### 2. Inheritance
Inheritance is implemented using the `User` class as the parent class. Both the `Customer` and `Admin` classes inherit from `User`.

- The `User` class contains common attributes such as name and email.
- The `Customer` class inherits these attributes and adds a customer ID and a list of owned books.
- The `Admin` class also inherits the name and email attributes.

I used `super().__init__(name, email)` in both child classes to call the parent class constructor and reuse its code.

### 3. One-to-Many Relationship
The one-to-many relationship is implemented between the `Customer` and `Book` classes.

One customer can own multiple books. In the `Customer` class, I created an empty list called `owned_books` to store the books belonging to that customer.

The `add_owned_book()` method adds books to this list. This allows one customer to have several books associated with them.

### 4. Many-to-Many Relationship
The many-to-many relationship is implemented using the `CustomerBook` class and the `customer_book_records` list in the `Bookstore` class.

One customer can select multiple books from the bookstore catalogue, and one catalogue book can be selected by multiple customers.

The `CustomerBook` class connects a customer to a book. The `select_catalogue_book()` method creates these connections and stores them in `customer_book_records`.

This allows the application to maintain multiple customer-book relationships while preventing the same customer from selecting the same catalogue book more than once.

## Project Structure

- `main.py` - Starts the application.
- `cli.py` - Contains the command-line menu.
- `lib/` - Contains the application classes and data management.
- `data/` - Stores bookstore information.

## Requirements

- Python 3.14 or compatible Python 3 version.

## How to Run

Open the terminal in the project folder and run:

    python3 main.py

## Data Storage

Booklenda uses JSON to save and load customer and book information.

The data is stored in:

    data/bookstore.json

