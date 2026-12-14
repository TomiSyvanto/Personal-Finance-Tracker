from pathlib import Path
import pandas as pd


DATA_DIR = Path(__file__).resolve().parent / "data"
TRANSACTIONS_FILE = DATA_DIR / "transactions.csv"

DATA_DIR.mkdir(exist_ok=True)

def load_transactions():
    if TRANSACTIONS_FILE.exists():
        return pd.read_csv(TRANSACTIONS_FILE)

    return pd.DataFrame(columns=[
        "ID",
        "Date",
        "Type",
        "Category",
        "Amount",
        "Description"
    ])

def save_transactions(transactions):
    transactions.to_csv(TRANSACTIONS_FILE, index=False)

def add_transaction(date, transaction_type, category, amount, description):
    transactions = load_transactions()

    if transactions.empty:
        new_id = 1
    else:
        new_id = transactions["ID"].max() + 1

    new_transaction = {
        "ID": new_id,
        "Date": date,
        "Type": transaction_type,
        "Category": category.strip(),
        "Amount": amount,
        "Description": description.strip()
    }

    transactions.loc[len(transactions)] = new_transaction

    save_transactions(transactions)

def delete_transaction(transaction_id):
    transactions = load_transactions()

    transactions = transactions[
        transactions["ID"] != transaction_id
    ]

    save_transactions(transactions)

