
class BankAccount:
    def __init__(self, account_holder: str, initial_balance: float = 0.0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.account_holder = account_holder
        self.balance = initial_balance
        self.transactions = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount
        self.transactions.append({
            "type": "deposit",
            "amount": amount
        })

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
        self.transactions.append({
            "type": "withdraw",
            "amount": amount
        })

    def get_balance(self) -> float:
        return self.balance
    
    def get_transactions(self) -> list:
        return self.transactions
