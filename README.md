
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

- **Inheritance:** Customer and Admin inherit from the User class.
- **Encapsulation:** The Book class uses a property to control book prices.
- **One-to-many relationship:** One customer can have multiple personally owned books.
- **Many-to-many relationship:** Multiple customers can select multiple books from the shared catalogue.
- **Association class:** CustomerBook connects customers and catalogue books.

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

