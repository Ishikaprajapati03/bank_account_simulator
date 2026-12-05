"""Command-line menu for the bank account simulator."""

from analysis import balance_graph, monthly_graph, detect_outliers
from models import (
    BankAccount,
    CurrentAccount,
    InsufficientBalanceError,
    SavingsAccount,
)


def create_account():
    name = input("Enter Account Holder Name: ")
    account_number = input("Enter Account Number: ")
    print("\n1. Savings Account")
    print("2. Current Account")
    choice = input("Choose Account Type: ")
    if choice == "1":
        return SavingsAccount(name, account_number, 1000)
    if choice == "2":
        return CurrentAccount(name, account_number, 1000)
    print("Invalid Account Type!")
    return None


def run():
    print("WELCOME TO BANK ACCOUNT SIMULATOR")
    account = create_account()
    if account is None:
        return

    while True:
        print("\n----- BANK MENU -----")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Add Interest")
        print("5. Balance Over Time Graph")
        print("6. Monthly Transaction Graph")
        print("7. Detect Unusual Transactions")
        print("8. Exit")
        try:
            option = int(input("Enter Your Choice: "))
            if option == 1:
                account.deposit(float(input("Enter Deposit Amount: ")))
            elif option == 2:
                account.withdraw(float(input("Enter Withdrawal Amount: ")))
            elif option == 3:
                account.check_balance()
            elif option == 4:
                if isinstance(account, SavingsAccount):
                    account.add_interest()
                else:
                    print("Interest is only for Savings Account.")
            elif option == 5:
                balance_graph()
            elif option == 6:
                monthly_graph()
            elif option == 7:
                detect_outliers()
            elif option == 8:
                print("Thank you for using our Bank!")
                break
            else:
                print("Invalid Choice!")
        except InsufficientBalanceError as error:
            print("Error:", error)
        except ValueError:
            print("Please enter a valid number!")


if __name__ == "__main__":
    run()
