Project Title:
Monthly Expense Tracker Using Python

The objective of this project is to:
Store daily expenses
Search expenses by date
View monthly transactions
Calculate total expenses
Generate monthly reports
Save data permanently using JSON files
Technologies Used
Python
JSON File Handling
Features
Add Expense
View All Expenses
Search Expense by Date
View Monthly Transactions
Calculate Total Expenses
Category-wise Summary
Monthly Report
Data Persistence using JSON
Project Working
1. Add Expense

The user enters:

Date
Category
Amount

Example:

20-06-2026
Food
250

The program stores it in a dictionary:

{
    "date": "20-06-2026",
    "category": "Food",
    "amount": 250
}

and appends it to the expenses list.

2. Save Data

Whenever a new expense is added, the program saves all expenses into:

expenses.json

This prevents data loss after closing the program.

Example:

[
  {
    "date": "20-06-2026",
    "category": "Food",
    "amount": 250
  }
]
3. Search By Date

The user enters a date.

Example:

20-06-2026

The program checks all expenses and displays matching records.

4. Monthly Transactions

The user enters:

06-2026

The program extracts the month and year from each expense date and displays all transactions belonging to that month.

5. Total Expenses

The program uses:

sum(expense["amount"] for expense in expenses)

to calculate total spending.

Example:

Food = 250
Travel = 100

Total = 350
6. Category Summary

The program groups expenses based on category.

Example:

Food = 500
Travel = 300
Shopping = 1000

This helps users understand spending patterns.

7. Monthly Report

The monthly report displays:

Total expenses
Category-wise spending
Highest expense
Most spending category

Example:

Month : 06-2026

Total Expenses : ₹4500

Food : ₹1500
Travel : ₹1000
Shopping : ₹2000

Highest Expense :
Shopping ₹1200

Most Spending Category :
Shopping
Concepts Used
Python Concepts
Functions
Lists
Dictionaries
Loops
Conditional Statements
File Handling
JSON
Exception Handling
