# Banking Management System

## Overview

A console-based Banking Management System built using Python. The application allows users to create bank accounts, deposit and withdraw money, update account information, view account details, and delete accounts. All user data is stored persistently using a JSON database.

---

## Features

* Create Bank Account
* Deposit Money
* Withdraw Money
* View Account Details
* Update Account Information
* Delete Account
* Persistent Data Storage using JSON
* Unique Account Number Generation

---

## Technologies Used

* Python
* JSON
* Object-Oriented Programming (OOP)
* File Handling

---

## Project Structure

```text
Banking-Management-System/
│
├── bank.py
├── data.json
└── README.md
```

---

## Functionalities

### Create Account

* Collects user information
* Generates a unique account number
* Stores account details in JSON format

### Deposit Money

* Verifies account credentials
* Updates account balance

### Withdraw Money

* Validates available balance
* Updates account balance after withdrawal

### View Details

* Displays account information after authentication

### Update Details

* Allows modification of:

  * Name
  * Email
  * PIN

### Delete Account

* Removes account permanently after confirmation

---

## Concepts Demonstrated

* Classes and Objects
* Class Methods
* List Comprehensions
* JSON Serialization
* Exception Handling
* File Persistence
* Data Validation

---

## Future Improvements

* Password Encryption
* Transaction History
* Interest Calculation
* Account Types (Savings/Current)
* GUI using Tkinter
* Database Integration using MySQL or SQLite
* Login System

---

## How to Run

```bash
python bank.py
```

---

## Learning Outcomes

This project helped in understanding:

* Python OOP concepts
* CRUD operations
* JSON file handling
* User authentication
* Data persistence
* Real-world application design

```
```
