from fastapi import FastAPI, HTTPException

from application import BankAccountAdapter, QueryAccountAdapter, add_bank_account_adapter

app = FastAPI()


@app.get("/list_accounts")
def list_accounts():
    return QueryAccountAdapter.find_all()

@app.get("/get_account_by_id")
def get_account_by_id(id: int) -> BankAccountAdapter | None:
    bacct = QueryAccountAdapter.find_by_id(id)
    if bacct is None:
        return None
    return bacct




@app.post("/create_account")
def create_account(account: BankAccountAdapter) -> BankAccountAdapter:
    new_account = add_bank_account_adapter(account)
    return new_account


@app.post("/deposit")
def deposit(account_id: int, amount: int):
    account = QueryAccountAdapter.find_by_id(account_id=account_id)
    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")
    account.deposit(amount)
    return {"Deposited successfully": amount}