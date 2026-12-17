class BankingService:

    def __init__(self):
        self.balance = 1000.0

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.balance += amount
        return self.balance

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
        return self.balance

    def get_balance(self):
        return self.balance