
# Booklenda - Bookstore Management System

## About the Project

This is a Python project that I created to manage a bookstore. It allows users to add books, register customers, create orders, view records and update information.

The program also saves data in a JSON file so that the information is not lost when the program is closed.

## Features

- Add books
- View books
- Register customers
- View customers
- Create orders
- View orders
- Update book details
- Update customer details
- Save and load data

## OOP Concepts Used

**Inheritance:** I created a User class which is inherited by the Customer and Admin classes.

**Encapsulation:** I used properties and setters in the Book class to control the price and quantity of books.

**One-to-Many Relationship:** One customer can have many orders, but each order belongs to one customer.

**Many-to-Many Relationship:** One order can contain different books, and the same book can be included in different orders. I used the OrderItem class to connect them.

## Technologies Used

- Python
- JSON
- Git and GitHub

## How to Run

Open the project folder in the terminal and run:


python3 main.py

Follow the instructions displayed in the menu.

## Author

Created as part of my Python OOP independent project.
