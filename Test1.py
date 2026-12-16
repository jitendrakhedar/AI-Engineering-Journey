# amounts = [100, 200, 300, 400, 500]

# large_transactions = [
#     amount 
#     for amount in amounts 
#         if amount >= 300
# ]

# print(large_transactions)

# def calculate_total(amounts: list[float]) -> float:
#     return sum(amounts)


# transactions = [100, 200, 300]

# total = calculate_total(transactions)

# print(total)


transactions = [
    {"type": "deposit", "amount": 500},
    {"type": "withdraw", "amount": 200},
    {"type": "deposit", "amount": 1000},
    {"type": "withdraw", "amount": 300}
]


total_deposits = sum(
    transaction["amount"]
    for transaction in transactions
        if(transaction["type"]) == "deposit"
)

total_withdraw = sum(
    transaction["amount"]
    for transaction in transactions
        if(transaction["type"]) == "withdraw"
)

new_dic = {}
new_dic["total_deposits"] = total_deposits
new_dic["total_withdraw"] = total_withdraw
new_dic["new_balance"] = total_deposits - total_withdraw
print(new_dic)

def withdraw_money(balance: float, amount: float): 
    if(amount <= 0):
        raise ValueError("Withdrawal amount must be positive")
    if(amount > balance):
        raise ValueError("Amount exceeds balance")
    return balance - amount

def safe_withdraw(balance: float, amount: float) -> float | str:
    try:
        return withdraw_money(balance, amount)

    except ValueError as error:
        return f"Transaction failed: {error}"

print(safe_withdraw(new_dic["new_balance"], -100))        

