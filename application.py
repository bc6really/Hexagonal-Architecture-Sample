from typing import Any

import fastapi

from domain import BankAccount
from services import QueryBankAccountPort

from pydantic import BaseModel

from storage import InMemoryQueryBankAccount, InMemoryCommandBankAccount, InMemoryTransaction


class BankAccountAdapter(BaseModel):
    id: int
    name: str
    balance: int

    def to_BankAccount(self) -> BankAccount:
        return BankAccount(id=self.id, name=self.name, balance=self.balance)

    def deposit(self, amount: int) -> None:
        stored_account = InMemoryQueryBankAccount().find_by_id(account_id=self.id)
        InMemoryTransaction(stored_account).deposit(amount)
        self.balance = stored_account.balance

    def withdraw(self, amount: int) -> None:
        stored_account = InMemoryQueryBankAccount().find_by_id(account_id=self.id)
        InMemoryTransaction(stored_account).withdraw(amount)(amount)
        self.balance = stored_account.balance


def bank_account_to_adapter(account: BankAccount) -> BankAccountAdapter | None:
    if account is None:
        return None
    print("Account ID:", account.id)
    print("Account Name:", account.name)
    print("Account Balance:", account.balance)
    return BankAccountAdapter(id=int(account.id), name=account.name, balance=int(account.balance))


def add_bank_account_adapter(account: BankAccountAdapter) -> BankAccountAdapter:
    new_account = InMemoryCommandBankAccount.create_account(account_id=account.id, name=account.name, amount=account.balance)
    return bank_account_to_adapter(new_account)


class QueryAccountAdapter(BaseModel):
    @staticmethod
    def find_by_id(account_id: int) -> BankAccountAdapter | None:
        acct = InMemoryQueryBankAccount().find_by_id(account_id)
        return bank_account_to_adapter(acct)

    @staticmethod
    def find_all() -> list[BankAccountAdapter] | None:
        accts = InMemoryQueryBankAccount().find_all()
        if accts is None:
            return None
        all_accounts = []
        for acct in accts:
            all_accounts.append(bank_account_to_adapter(acct))
        return all_accounts
