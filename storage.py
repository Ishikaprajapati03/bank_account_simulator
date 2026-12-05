"""CSV storage helpers for the bank account simulator."""

import csv
from datetime import datetime
from pathlib import Path


TRANSACTIONS_FILE = Path(__file__).with_name("transactions.csv")
FIELDS = ["Date", "Account Number", "Account Type", "Transaction", "Amount", "Balance"]


def save_transaction(account, transaction_type, amount):
    """Append one transaction, writing the CSV header for a new file."""
    file_exists = TRANSACTIONS_FILE.exists() and TRANSACTIONS_FILE.stat().st_size > 0
    with TRANSACTIONS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(FIELDS)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            account.account_number,
            type(account).__name__,
            transaction_type,
            amount,
            account.balance,
        ])


def load_transactions():
    """Return all transaction rows as dictionaries."""
    if not TRANSACTIONS_FILE.exists():
        return []
    with TRANSACTIONS_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))
