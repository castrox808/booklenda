# Booklenda - Bookstore Management System

## Project Overview

Booklenda is a Python command-line application that helps manage customers and books in a bookstore.

## Features

1. Register customer
2. View customers
3. Add catalogue book
4. View catalogue books
5. Update book price
6. Add a book owned by a customer
7. Select a catalogue book for a customer
8. Save and exit

## Object-Oriented Programming Concepts

### 1. Encapsulation

I used encapsulation in the Book class. I used the property and price setter to control how the price is accessed and updated. The setter checks if the new price is negative and raises a ValueError if it is. This helps prevent invalid prices from being stored.

### 2. Inheritance

I used the User class as the parent class. Both Customer and Admin inherit from User.

The User class contains common attributes such as name and email.

The Customer class inherits these attributes and also has a customer ID and a list of owned books.

The Admin class also inherits the name and email attributes from User.

I used super().__init__(name, email) in both child classes to reuse the constructor from the parent class.

### 3. One-to-Many Relationship

The one-to-many relationship is between Customer and Book.

One customer can own many books. In the Customer class, I created an empty list called owned_books to store the books belonging to that customer.

The add_owned_book() method is used to add books to the customer's list.

### 4. Many-to-Many Relationship

I implemented the many-to-many relationship using the CustomerBook class and the customer_book_records list in the Bookstore class.

Many customers can select multiple books from the catalogue, and the same catalogue book can be selected by different customers.

The CustomerBook class connects a customer to a book. The select_catalogue_book() method creates these connections and stores them in customer_book_records.

This also prevents the same customer from selecting the same catalogue book more than once.

## Project Structure

- main.py - Starts the application.
- cli.py - Contains the command-line menu.
- lib/ - Contains the application classes and data management.
- data/ - Stores bookstore information.

## How to Run

Open the terminal in the project folder and run:

    python3 main.py

## Data Storage

Booklenda uses JSON to save and load customer and book information.

The data is stored in:

    data/bookstore.json

