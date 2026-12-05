"""Account models and account-related rules."""

from storage import save_transaction


class InsufficientBalanceError(Exception):
    """Raised when a withdrawal exceeds the available limit."""


class BankAccount:
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Enter a valid amount!")
            return
        self.balance += amount
        save_transaction(self, "Deposit", amount)
        print("Money deposited successfully!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount!")
            return
        if amount > self.balance:
            raise InsufficientBalanceError("Insufficient Balance!")
        self.balance -= amount
        save_transaction(self, "Withdrawal", amount)
        print("Money withdrawn successfully!")

    def check_balance(self):
        print("Your Balance is: Rs.", self.balance)


class SavingsAccount(BankAccount):
    def add_interest(self):
        interest = self.balance * 0.05
        self.balance += interest
        save_transaction(self, "Interest", interest)
        print("Interest Added: Rs.", round(interest, 2))


class CurrentAccount(BankAccount):
    def __init__(self, name, account_number, balance):
        super().__init__(name, account_number, balance)
        self.overdraft_limit = 5000

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount!")
            return
        if amount > self.balance + self.overdraft_limit:
            raise InsufficientBalanceError("Overdraft Limit Exceeded!")
        self.balance -= amount
        save_transaction(self, "Withdrawal", amount)
        print("Withdrawal successful!")
