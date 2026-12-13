class BankAccount:
    def __init__(self, accountNumber, balance=0.0):
        if balance < 0:
            raise ValueError()

        self.accountNumber = accountNumber
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError()

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError()

        if amount > self.getBalance():
            raise ValueError("Insufficient funds")

        self.balance -= amount

    def getBalance(self):
        return self.balance