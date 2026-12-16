
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Banking API")

# Temporary in-memory account balance
account_balance = 1000.0


class WithdrawalRequest(BaseModel):
    amount: float = Field(gt=0)


@app.get("/")
def home():
    return {"message": "Welcome to Banking API"}


@app.get("/balance")
def get_balance():
    return {"balance": account_balance}


@app.post("/withdraw")
def withdraw(request: WithdrawalRequest):
    global account_balance

    if request.amount > account_balance:
        raise HTTPException(
            status_code=400,
            detail="Insufficient balance"
        )

    account_balance -= request.amount

    return {
        "message": "Withdrawal successful",
        "withdrawn_amount": request.amount,
        "remaining_balance": account_balance
    }

@app.post("/deposit")
def deposit(request: WithdrawalRequest):
    global account_balance

    if request.amount == 0 or request.amount < 0:
        raise HTTPException(
            status_code=400,
            detail="Amount can't be zero or negative"
        )

    account_balance += request.amount

    return {
        "message": "Deposit successful",
        "deposit_amount": request.amount,
        "current_balance": account_balance
    }
