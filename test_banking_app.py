
import pytest
from banking_app import BankAccount


def test_initial_balance():
    account = BankAccount("Rahul", 1000)
    assert account.get_balance() == 1000


def test_deposit():
    account = BankAccount("Rahul", 1000)
    account.deposit(500)
    assert account.get_balance() == 1500


def test_withdrawal():
    account = BankAccount("Rahul", 1000)
    account.withdraw(300)
    assert account.get_balance() == 700


def test_invalid_deposit():
    account = BankAccount("Rahul", 1000)

    with pytest.raises(ValueError):
        account.deposit(-100)


def test_insufficient_balance():
    account = BankAccount("Rahul", 1000)

    with pytest.raises(ValueError):
        account.withdraw(1500)

def test_transaction_history():
    account = BankAccount("Rahul", 1000)
    account.deposit(500)      
    account.withdraw(400)
    account.get_transactions()
