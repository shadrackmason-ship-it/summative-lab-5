<<<<<<< HEAD
# Inventory Management System

## Summative Lab: Python REST API with Flask

### Student Information

**Name:** Mason Rakita

**Course:** Software Engineering

**Module:** Python REST API with Flask

---

# Project Overview

The Inventory Management System is a Flask-based REST API developed for a small retail company. It allows employees to manage inventory items through Create, Read, Update, and Delete (CRUD) operations. The system also integrates with the OpenFoodFacts API to retrieve real-time product information using product barcodes.

A Command Line Interface (CLI) is included to allow users to interact with the API directly from the terminal. Unit tests were written using `pytest` and `unittest.mock` to validate the API endpoints, CLI functionality, and external API integration.

---

# Objectives

* Develop a Flask REST API.
* Implement CRUD operations for inventory management.
* Store inventory using a simulated in-memory database (Python list).
* Integrate the OpenFoodFacts API.
* Develop a CLI application.
* Write automated unit tests.
* Document the project.

---

# Features

* View all inventory items
* View a single inventory item
* Add new inventory items
* Update inventory items
* Delete inventory items
* Search products using OpenFoodFacts API
* Error handling for invalid requests
* Automated unit testing

---

# Technologies Used

* Python 3
* Flask
* Requests
* Pytest
* Unittest.mock
* Git
* GitHub

---

# Project Structure

```text
summative-lab-5/
│
├── app.py
├── api.py
├── cli.py
├── inventory.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── tests/
│   ├── test_api.py
│   ├── test_cli.py
│   └── test_external_api.py
│
└── screenshots/
```

---

# Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Move into the project folder:

```bash
cd summative-lab-5
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment.

Linux/macOS:

```bash
source venv/bin/activate
```
Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Flask API

Start the server:

```bash
python app.py
```

The API will run on:

```
http://127.0.0.1:5000
```

---

# API Endpoints

## Home

```
GET /
```

Returns API information.

---

## Get All Inventory

```
GET /inventory
```

Returns all inventory items.

---

## Get One Item

```
GET /inventory/<id>
```

Returns one inventory item.

---

## Add Item

```
POST /inventory
```

Example JSON:

```json
{
  "name": "Sugar",
  "barcode": "123456789",
  "price": 180,
  "stock": 20
}
```

---

## Update Item

```
PATCH /inventory/<id>
```

Example JSON:

```json
{
  "price": 250,
  "stock": 40
}
```

---

## Delete Item

```
DELETE /inventory/<id>
```

Deletes an inventory item.

---

## Search Product

```
GET /product/<barcode>
```

Retrieves product information from the OpenFoodFacts API.

---

# CLI Application

Run the CLI:

```bash
python cli.py
```

Menu options:

1. View All Inventory
2. View One Item
3. Add Item
4. Update Item
5. Delete Item
6. Search Product
7. Exit

---

# Running Tests

Run all tests:

```bash
pytest
```

or

```bash
python -m pytest
```

Run a specific test file:

```bash
pytest tests/test_api.py
```

---

# Sample Inventory Data

```json
{
    "id": 1,
    "name": "Organic Almond Milk",
    "barcode": "737628064502",
    "price": 350,
    "stock": 20
}
```

---

# Error Handling

The application handles:

* Missing request data
* Invalid inventory IDs
* Product not found
* External API connection failures
* Invalid JSON requests

---

# Future Improvements

* Use a real database such as SQLite or PostgreSQL.
* Add user authentication.
* Develop a web-based frontend.
* Add pagination and search filters.
* Containerize the application using Docker.

---

# Screenshots

Include screenshots of:

* Flask API running
* Postman API requests
* CLI menu
* Test results
* GitHub repository

Place screenshots in the `screenshots/` folder.

---

# Author

**Mason Rakita**

Software Engineering Student

---

# License

This project was developed for educational purposes as part of a Software Engineering Summative Lab.
=======
# summative-lab-5
>>>>>>> 67145b7e6a62e911628b86e9ef55a7e347362dfa
