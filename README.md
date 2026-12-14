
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

**Inheritance:** The User class is inherited by Customer and Admin.

**Encapsulation:** Properties and setters in the Book class control book prices and quantities.

**One-to-Many Relationship:** One customer can have many orders, but each order belongs to one customer.

**Many-to-Many Relationship:** One customer can order many books, and one book can be ordered by many customers. The OrderItem class connects customers and books and stores the quantity ordered.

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
