# account = {
#     "type": "Saving",
#     "amount": 757000,
#     "status": "Active"
# }

# account["amount"] = 9000000
# account["holder"] = "Jitendra"
# print(account["amount"])
# print(account["holder"])

transactions = [
    {"type": "deposit", "amount": 500},
    {"type": "withdraw", "amount": 200},
    {"type": "deposit", "amount": 1000}
]

print(transactions[0])
print(transactions[1]["amount"])

total_deposits = sum(
    transaction["amount"]
    for transaction in transactions
    if transaction["type"] == "deposit"
)
print(total_deposits)
