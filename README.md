# TXON_01 - Command-Line Calculator & Unit Converter

An interactive command-line utility built with Python 3 for **Week 01** of the **TXON Python Development Internship**. This console application performs standard arithmetic calculations alongside common unit conversions with built-in error handling.

---

## Features

* **Arithmetic Calculator:** Supports Addition (`+`), Subtraction (`-`), Multiplication (`*`), and Division (`/`).
* **Unit Converter:**
  * **Temperature:** Celsius to Fahrenheit & Fahrenheit to Celsius
  * **Distance:** Kilometers to Miles & Miles to Kilometers
  * **Weight:** Kilograms to Pounds & Pounds to Kilograms
* **Continuous Menu Loop:** Runs inside a `while` loop allowing users to perform multiple operations until they choose to exit.
* **Exception Handling:** Uses `try-except` blocks to safely handle invalid non-numeric inputs (`ValueError`) and prevent crashes when dividing by zero (`ZeroDivisionError`).

---

## Tech Stack

* **Language:** Python 3
* **Concepts Used:** Functions, Conditional Statements (`if-elif-else`), Loops (`while`), Exception Handling (`try-except`)

---

## Project Structure

```text
TXON_01/
│
├── calculator.py       # Main Python script containing calculator and converter logic
├── requirements.txt    # Dependencies list (uses Python standard library only)
└── README.md           # Project documentation
