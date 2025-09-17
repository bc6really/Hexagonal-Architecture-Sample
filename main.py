from storage import InMemoryTransaction, InMemoryQueryBankAccount, InMemoryCommandBankAccount

if __name__ == '__main__':
    account = InMemoryCommandBankAccount().create_account(account_id=1, name="John", amount=500)
    print(account)
    print("finding the account:")
    qba = InMemoryQueryBankAccount()
    print(qba.find_by_name("John"))
    print("adding a deposit:")
    tx = InMemoryTransaction(account=account)
    tx.deposit(100)
    print(account.balance)
