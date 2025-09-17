from dataclasses import dataclass, field
from domain import BankAccount
from services import Transaction, TransactionPort, QueryBankAccountPort, CommandBankAccountPort

accounts: list[BankAccount] = []


# Adapters in the architecture. Concrete implementation.
@dataclass
class InMemoryQueryBankAccount(QueryBankAccountPort):
    def find_by_id(self, account_id: int) -> BankAccount | None:
        for account in accounts:
            if account_id == account.id:
                return account
        return None

    def find_by_name(self, name: str) -> BankAccount | None:
        for account in accounts:
            if name == account.name:
                return account
        return None

    def find_all(self) -> list[BankAccount] | None:
        return accounts


class InMemoryCommandBankAccount(CommandBankAccountPort):
    @staticmethod
    def create_account(account_id, name, amount) -> BankAccount:
        account = BankAccount(account_id, name, amount)
        accounts.append(account)
        return account


transactions: list[Transaction] = []


@dataclass
class InMemoryTransaction(TransactionPort):
    account: BankAccount

    def deposit(self, amount: int):
        tx = Transaction(self.account)
        tx.deposit(amount)
        transactions.append(tx)

    def withdraw(self, amount: int):
        tx = Transaction(self.account)
        tx.withdraw(amount)
        transactions.append(tx)
