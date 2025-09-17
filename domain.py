from dataclasses import dataclass


@dataclass
class BankAccount:
    id: int
    name: str
    balance: int
