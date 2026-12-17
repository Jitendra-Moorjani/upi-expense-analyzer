# UPI Expense Analyzer

A Python program that reads a bank statement, finds every UPI payment, puts each one into a category (food delivery, groceries, travel and so on), and writes a monthly report with spending by category, budget warnings and a few useful facts.

Project 1 of the AI Engineer Launchpad, Module 2: Python from Scratch.

## What it produces

`output/monthly_report.txt`: one section per month, then all months side by side. A part of the November section:

```
UPI Expense Report: November 2026
=================================
Money received:   Rs 99,048
Spent by UPI:     Rs 84,263 in 193 payments

Spending by category
  Rent                Rs 16,500  ##############################  20%
  Groceries           Rs 14,447  ##########################      17%
  Food delivery       Rs 9,313   #################               11%
  ...

Warning: Food delivery is Rs 313 over its budget of Rs 9,000
Warning: Groceries is Rs 447 over its budget of Rs 14,000
```

`output/categorised_payments.csv`: every UPI payment with its date, merchant, category and amount.

## Files

| File | What it does |
|---|---|
| `main.py` | Runs the whole program, step by step |
| `settings.py` | File names, category keywords, monthly budgets and report settings |
| `transactions.py` | The `Transaction` class, and reading the statement CSV |
| `categories.py` | Finds the merchant and the category of each UPI payment |
| `summary.py` | Adds up each month: totals, categories, budgets and facts |
| `report.py` | Builds the report and saves the output files |
| `data/bank_statement.csv` | The bank statement: 612 rows, September to November 2026 |
| `output/` | The program saves its results here |

## How to run

The program uses only Python's built-in modules, so there is nothing to install.

From the project folder, in the VS Code terminal, with the virtual environment active:

```
python main.py
```

On a Mac, use `python3 main.py` if `python` is not found.

## The data

`data/bank_statement.csv` is made up. It looks like a real bank statement export, with the columns Date, Narration, Ref No, Debit, Credit and Balance. It has three rows with a broken amount on purpose; the program skips them and prints a warning.
