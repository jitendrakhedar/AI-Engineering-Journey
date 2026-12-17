from fastapi import FastAPI, HTTPException, Query
from app.models import TransactionRequest
from app.services import BankingService

app = FastAPI()

banking_service = BankingService()

@app.get("/accounts/{account_id}")
def get_account(account_id: int):
    return {
        "account_id": account_id,
        "balance": banking_service.get_balance()
    }

@app.get("/transactions")
def get_transactions(
    limit: int = Query(default=5, ge=1, le=100),
    transaction_type: str = "all"
):
    return {
        "limit": limit,
        "transaction_type": transaction_type
    }

@app.get("/balance")
def get_balance():
    return {"balance": banking_service.get_balance()}

@app.post("/deposit")
def deposit(request: TransactionRequest):
    balance = banking_service.deposit(request.amount)
    return {"new_balance": balance}

@app.post("/withdraw")
def withdraw(request: TransactionRequest):
    try:
        balance = banking_service.withdraw(request.amount)
        return {"new_balance": balance}

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
    