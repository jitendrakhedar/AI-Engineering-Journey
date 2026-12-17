from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_balance():
    response = client.get("/balance")

    assert response.status_code == 200
    assert "balance" in response.json()


def test_get_account():
    response = client.get("/accounts/101")

    assert response.status_code == 200
    assert response.json()["account_id"] == 101


def test_get_transactions():
    response = client.get("/transactions?limit=5")

    assert response.status_code == 200
    assert response.json()["limit"] == 5


def test_invalid_transaction_limit():
    response = client.get("/transactions?limit=0")

    assert response.status_code == 422