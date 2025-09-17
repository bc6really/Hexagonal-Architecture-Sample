from typing import Protocol

from domain import BankAccount


class Transaction:
    def __init__(self, bankAccount: BankAccount):
        self.bankAccount = bankAccount

    def withdraw(self, amount: int):
        self.bankAccount.balance -= amount

    def deposit(self, amount: int):
        self.bankAccount.balance += amount

# Secret sauce here. The protocols separate the core of the architecture from the adapters.
class QueryBankAccountPort(Protocol):
    def find_by_id(self, id: int) -> BankAccount | None:
        pass

    def find_by_name(self, name: str) -> BankAccount | None:
        pass


class CommandBankAccountPort(Protocol):
    @staticmethod
    def create_account(account_id, name, amount) -> BankAccount:
        pass


class TransactionPort(Protocol):
    def deposit(self, amount: int):
        pass

    def withdraw(self, amount: int):
        pass
