# summary.py
# Adds up the transactions of each month: totals, categories, budgets and a few facts.

from settings import MONTHLY_BUDGETS, SMALL_PAYMENT_LIMIT, UNCATEGORISED


def find_months(transactions):
    """Return the months in the statement, in order, like ["2026-09", "2026-10"]."""
    months = set()
    for transaction in transactions:
        months.add(transaction.month())
    return sorted(months)


def summarise_month(transactions, month):
    """Work out all the numbers for one month and return them in a dictionary."""
    money_in = 0
    upi_spent = 0
    upi_count = 0
    category_totals = {}
    merchant_counts = {}
    uncategorised_counts = {}
    small_count = 0
    small_total = 0
    biggest = None

    for transaction in transactions:
        if transaction.month() != month:
            continue

        # Money in: every credit, UPI or not (salary, refunds, friends paying back)
        money_in += transaction.credit

        # Everything below is about UPI payments only
        if not transaction.is_upi_payment():
            continue

        amount = transaction.debit
        upi_spent += amount
        upi_count += 1

        # Total for each category
        category = transaction.category
        category_totals[category] = category_totals.get(category, 0) + amount

        # How many times we paid each merchant
        merchant = transaction.merchant
        merchant_counts[merchant] = merchant_counts.get(merchant, 0) + 1

        # Merchants that matched no keyword
        if category == UNCATEGORISED:
            uncategorised_counts[merchant] = uncategorised_counts.get(merchant, 0) + 1

        # Small payments
        if amount < SMALL_PAYMENT_LIMIT:
            small_count += 1
            small_total += amount

        # The biggest payment so far
        if biggest is None or amount > biggest.debit:
            biggest = transaction

    # The merchant we paid most often
    most_frequent = ""
    most_frequent_count = 0
    for merchant, count in merchant_counts.items():
        if count > most_frequent_count:
            most_frequent = merchant
            most_frequent_count = count

    return {
        "month": month,
        "money_in": money_in,
        "upi_spent": upi_spent,
        "upi_count": upi_count,
        "category_totals": category_totals,
        "uncategorised_counts": uncategorised_counts,
        "small_count": small_count,
        "small_total": small_total,
        "biggest": biggest,
        "most_frequent": most_frequent,
        "most_frequent_count": most_frequent_count,
    }


def find_budget_warnings(category_totals):
    """Return (category, spent, budget) for every category over its budget."""
    warnings = []
    for category, budget in MONTHLY_BUDGETS.items():
        spent = category_totals.get(category, 0)
        if spent > budget:
            warnings.append((category, spent, budget))
    return warnings


def summarise_all(transactions):
    """Summarise every month and return a list of month summaries."""
    summaries = []
    for month in find_months(transactions):
        summary = summarise_month(transactions, month)
        summaries.append(summary)
        print(f"  {month}: {summary['upi_count']} UPI payments")
    return summaries
