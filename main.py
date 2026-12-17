# main.py
# Runs the UPI Expense Analyzer from start to finish.
# Run it from the project folder with:  python main.py

from settings import STATEMENT_FILE, REPORT_FILE, CATEGORISED_FILE
from transactions import load_transactions
from categories import categorise
from summary import summarise_all
from report import build_report, month_section, save_report, save_categorised_payments

print("UPI Expense Analyzer")
print()

print("Step 1: Reading the bank statement")
transactions = load_transactions(STATEMENT_FILE)

if len(transactions) == 0:
    print("Stopped: there are no transactions to analyse.")
else:
    print()
    print("Step 2: Finding the merchant and category of each UPI payment")
    categorise(transactions)

    print()
    print("Step 3: Adding up each month")
    summaries = summarise_all(transactions)

    print()
    print("Step 4: Writing the report")
    report_lines = build_report(summaries)
    save_report(report_lines, REPORT_FILE)
    save_categorised_payments(transactions, CATEGORISED_FILE)

    print()
    print("Step 5: The latest month")
    print()
    latest_month_lines = month_section(summaries[-1])
    for line in latest_month_lines:
        print(line)
