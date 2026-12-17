# settings.py
# All the settings of the project in one place.
# The other files import what they need from here.

# ------------------------------------------------------------
# File names
# ------------------------------------------------------------
# The bank statement we read
STATEMENT_FILE = "data/bank_statement.csv"

# The report we write, and every UPI payment with its category
REPORT_FILE = "output/monthly_report.txt"
CATEGORISED_FILE = "output/categorised_payments.csv"

# ------------------------------------------------------------
# Categories
# A payment goes into a category when one of the category's
# keywords appears in its narration. Keywords are in small letters.
# ------------------------------------------------------------
CATEGORY_KEYWORDS = {
    "Rent": ["rent "],
    "Food delivery": ["swiggy", "zomato"],
    "Groceries": ["blinkit", "zepto", "bigbasket", "dmart",
                  "provision", "vegetables"],
    "Eating out": ["tea stall", "chaayos", "coffee", "ananda bhavan",
                   "mtr restaurant", "truffles"],
    "Travel": ["rapido", "uber", "ola cabs", "namma metro", "irctc", "redbus"],
    "Fuel": ["petrol", "indian oil"],
    "Bills and recharge": ["reliance jio", "fibernet", "bescom", "bwssb"],
    "Shopping": ["amazon", "flipkart", "myntra", "meesho", "decathlon"],
    "Entertainment": ["bookmyshow", "pvr", "netflix", "spotify"],
    "Health and fitness": ["pharmacy", "medicals", "cult fit"],
    "Investments": ["groww"],
}

# The category for payments that match no keyword
UNCATEGORISED = "Uncategorised"

# ------------------------------------------------------------
# Monthly budget for each category, in rupees
# ------------------------------------------------------------
MONTHLY_BUDGETS = {
    "Rent": 16500,
    "Food delivery": 9000,
    "Groceries": 14000,
    "Eating out": 7000,
    "Travel": 8000,
    "Fuel": 2000,
    "Bills and recharge": 3500,
    "Shopping": 8000,
    "Entertainment": 2000,
    "Health and fitness": 3500,
    "Investments": 5000,
}

# ------------------------------------------------------------
# Report settings
# ------------------------------------------------------------
BAR_WIDTH = 30            # the longest bar in the report has 30 # characters
SMALL_PAYMENT_LIMIT = 100 # payments below this many rupees count as "small"

MONTH_NAMES = {
    "01": "January", "02": "February", "03": "March", "04": "April",
    "05": "May", "06": "June", "07": "July", "08": "August",
    "09": "September", "10": "October", "11": "November", "12": "December",
}
