# report.py
# Turns the month summaries into a text report, and saves the output files.

import csv

from settings import BAR_WIDTH, MONTH_NAMES, SMALL_PAYMENT_LIMIT
from summary import find_budget_warnings


def rupees(amount):
    """1499.0 -> "Rs 1,499" """
    return f"Rs {round(amount):,}"


def month_title(month):
    """"2026-09" -> "September 2026" """
    return MONTH_NAMES[month[5:7]] + " " + month[0:4]


def make_bar(amount, largest):
    """A bar of # characters. The largest amount gets BAR_WIDTH characters."""
    if largest == 0:
        return ""
    length = round(amount / largest * BAR_WIDTH)
    return "#" * length


def month_section(summary):
    """Build the report lines for one month."""
    lines = []
    title = "UPI Expense Report: " + month_title(summary["month"])
    lines.append(title)
    lines.append("=" * len(title))
    money_in = rupees(summary["money_in"])
    spent = rupees(summary["upi_spent"])
    lines.append(f"Money received:   {money_in}")
    lines.append(f"Spent by UPI:     {spent} in {summary['upi_count']} payments")
    lines.append("")

    # Categories, biggest first
    lines.append("Spending by category")
    totals = summary["category_totals"]
    ordered = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    largest = ordered[0][1]
    for category, amount in ordered:
        share = amount / summary["upi_spent"] * 100
        bar = make_bar(amount, largest)
        # Add spaces after the bar, so the % column lines up
        bar = bar + " " * (BAR_WIDTH + 2 - len(bar))
        lines.append(f"  {category:<20}{rupees(amount):<11}{bar}{round(share)}%")
    lines.append("")

    # Budget warnings
    warnings = find_budget_warnings(totals)
    if len(warnings) == 0:
        lines.append("Budgets: every category is within its budget")
    for category, spent, budget in warnings:
        over = rupees(spent - budget)
        limit = rupees(budget)
        lines.append(f"Warning: {category} is {over} over its budget of {limit}")
    lines.append("")

    # A few facts
    biggest = summary["biggest"]
    payment = rupees(biggest.debit)
    lines.append(f"Biggest payment:  {payment} to {biggest.merchant} on {biggest.date}")

    name = summary["most_frequent"]
    count = summary["most_frequent_count"]
    lines.append(f"Most frequent:    {name}, {count} payments")

    count = summary["small_count"]
    total = rupees(summary["small_total"])
    limit = rupees(SMALL_PAYMENT_LIMIT)
    lines.append(f"Small payments:   {count} payments under {limit} added up to {total}")

    # Merchants with no category
    uncategorised = summary["uncategorised_counts"]
    if len(uncategorised) > 0:
        names = []
        for merchant, count in uncategorised.items():
            names.append(f"{merchant} ({count})")
        lines.append("No category:      " + ", ".join(names))
    lines.append("")
    return lines


def overview_section(summaries):
    """Build the report lines that compare all the months."""
    lines = []
    lines.append("All months")
    lines.append("==========")
    largest = 0
    for summary in summaries:
        if summary["upi_spent"] > largest:
            largest = summary["upi_spent"]
    for summary in summaries:
        name = month_title(summary["month"])
        amount = summary["upi_spent"]
        lines.append(f"  {name:<16}{rupees(amount):<11}{make_bar(amount, largest)}")
    return lines


def build_report(summaries):
    """All the report lines: one section per month, then the overview."""
    lines = []
    for summary in summaries:
        lines.extend(month_section(summary))
    lines.extend(overview_section(summaries))
    return lines


def save_report(lines, file_name):
    """Write the report lines to a text file."""
    with open(file_name, "w") as file:
        for line in lines:
            file.write(line + "\n")
    print(f"  Saved the report to {file_name}")


def save_categorised_payments(transactions, file_name):
    """Write every UPI payment with its merchant and category to a CSV file."""
    rows = []
    for transaction in transactions:
        if transaction.is_upi_payment():
            # 1499.0 -> "1499.00"
            amount = f"{transaction.debit:.2f}"
            row = [transaction.date, transaction.merchant, transaction.category, amount]
            rows.append(row)

    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Merchant", "Category", "Amount"])
        writer.writerows(rows)
    print(f"  Saved {len(rows)} UPI payments to {file_name}")
