# categories.py
# Finds the merchant of every UPI row and puts each UPI payment into a category.

from settings import CATEGORY_KEYWORDS, UNCATEGORISED


def find_merchant(narration):
    """Get the merchant name out of a UPI narration.

    A UPI narration has 7 parts separated by "/":
    UPI / DR / reference number / NAME / bank / UPI ID / remark
    The name is part number 3 (counting from 0).
    """
    parts = narration.split("/")
    if len(parts) < 4:
        return "Unknown"
    # .title() makes "BHARATH TEA STALL" into "Bharath Tea Stall"
    return parts[3].strip().title()


def find_category(narration):
    """Return the first category whose keyword appears in the narration."""
    text = narration.lower()                  # keywords are in small letters too
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return category
    return UNCATEGORISED


def categorise(transactions):
    """Fill in the merchant and category of every UPI row."""
    categorised = 0
    uncategorised = 0

    for transaction in transactions:
        if not transaction.is_upi():
            continue                          # salary, ATM and EMI rows are not UPI

        transaction.merchant = find_merchant(transaction.narration)
        transaction.category = find_category(transaction.narration)

        if transaction.is_upi_payment():
            if transaction.category == UNCATEGORISED:
                uncategorised += 1
            else:
                categorised += 1

    print(f"  Categorised {categorised} UPI payments")
    print(f"  {uncategorised} UPI payments matched no keyword")
