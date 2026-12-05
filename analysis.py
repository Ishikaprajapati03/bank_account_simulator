"""Charts and simple transaction analysis."""

import numpy as np
import matplotlib.pyplot as plt

from storage import load_transactions


def balance_graph():
    rows = load_transactions()
    if not rows:
        print("No transaction data available.")
        return
    dates = [row["Date"] for row in rows]
    balances = [float(row["Balance"]) for row in rows]
    plt.plot(dates, balances, marker="o")
    plt.title("Balance Over Time")
    plt.xlabel("Date")
    plt.ylabel("Balance (Rs.)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def monthly_graph():
    rows = load_transactions()
    if not rows:
        print("No transaction data available.")
        return
    monthly_data = {}
    for row in rows:
        month = row["Date"][:7]
        monthly_data.setdefault(month, [0, 0])
        amount = float(row["Amount"])
        if row["Transaction"] == "Deposit":
            monthly_data[month][0] += amount
        elif row["Transaction"] == "Withdrawal":
            monthly_data[month][1] += amount
    months = list(monthly_data)
    deposits = [monthly_data[month][0] for month in months]
    withdrawals = [monthly_data[month][1] for month in months]
    x = np.arange(len(months))
    width = 0.35
    plt.bar(x - width / 2, deposits, width, label="Deposits")
    plt.bar(x + width / 2, withdrawals, width, label="Withdrawals")
    plt.title("Monthly Deposits vs Withdrawals")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.xticks(x, months, rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()


def detect_outliers():
    rows = load_transactions()
    if len(rows) < 2:
        print("Not enough transactions!")
        return
    amounts = np.array([float(row["Amount"]) for row in rows])
    mean = np.mean(amounts)
    std = np.std(amounts)
    print("Average:", round(mean, 2))
    print("Standard Deviation:", round(std, 2))
    unusual = [row for row in rows if float(row["Amount"]) > mean + 2 * std]
    print("\nUnusual Transactions:")
    if unusual:
        for row in unusual:
            print(row)
    else:
        print("No unusual transactions found.")
