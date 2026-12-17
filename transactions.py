# transactions.py
# Reads the bank statement CSV file and turns every row into a Transaction object.

import csv

class Transaction:
    """One row of the bank statement."""

    def __init__(self, date, narration, debit, credit):
        self.date = date              # text like "05-09-2026" (day-month-year)
        self.narration = narration    # the description the bank writes
        self.debit = debit            # money that went out (0 if none)
        self.credit = credit          # money that came in (0 if none)
        self.merchant = ""            # filled in later by categories.py
        self.category = ""            # filled in later by categories.py

    def is_upi(self):
        # UPI rows start with "UPI/"
        return self.narration[:4] == "UPI/"

    def is_upi_payment(self):
        # A UPI payment is a UPI row where money went out
        return self.is_upi() and self.debit > 0

    def month(self):
        # "05-09-2026" -> "2026-09"
        return self.date[6:10] + "-" + self.date[3:5]


def to_amount(text):
    """Turn amount text like "1,499.00" into the number 1499.0. Empty text means 0."""
    text = text.strip()
    if text == "":
        return 0.0
    text = text.replace(",", "")      # remove the thousands commas
    return float(text)                # raises ValueError if the text is not a number


def load_transactions(file_name):
    """Read the statement file and return a list of Transaction objects."""
    transactions = []
    skipped_rows = 0

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.DictReader(file)

            # Row 1 of the file is the header, so the data starts at row 2
            for row_number, row in enumerate(reader, start=2):
                try:
                    debit = to_amount(row["Debit"])
                    credit = to_amount(row["Credit"])
                except ValueError:
                    skipped_rows += 1
                    message = f"  Warning: skipped row {row_number}, the amount is not a number:"
                    print(message, f"Debit '{row['Debit']}', Credit '{row['Credit']}'")
                    continue

                date = row["Date"]
                narration = row["Narration"]
                transaction = Transaction(date, narration, debit, credit)
                transactions.append(transaction)

    except FileNotFoundError:
        print(f"  Stopped: the file '{file_name}' was not found.")
        return []

    print(f"  Read {len(transactions)} rows from {file_name}")
    print(f"  Skipped {skipped_rows} rows with a broken amount")
    return transactions
