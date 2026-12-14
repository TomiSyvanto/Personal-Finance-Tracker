# A storage for managing the collected data
# Using path to define where the .CSV -file is located
# Using pandas to read/write the .CSV file and calculate total amounts
from pathlib import Path
import pandas as pd

# Define path and add "data" folder to same path as current file
# Also define the path of transactions.CSV -file
data_dir = Path(__file__).resolve().parent / "data"
transactions_file = data_dir / "transactions.csv"

# Add the data-folder if it doesn't exist yet to the
# determined location
data_dir.mkdir(exist_ok=True)

# Creation of the function to load transaction data
# If the .CSV -file exists, pandas read content and return it to caller
def load_transactions():
    if transactions_file.exists():
        return pd.read_csv(transactions_file)

    # If the file does not exist, the function returns an empty table
    return pd.DataFrame(columns=[
        "ID",
        "Date",
        "Type",
        "Category",
        "Amount",
        "Description"
    ])

# Defines a function that writes given transaction data to the .CSV file
def save_transactions(transactions):
    transactions.to_csv(transactions_file, index=False)

# Defines a function that assigns a unique ID to transactions,
# adds it to existing table and updates the table to the .CSV -file
def add_transaction(date, transaction_type, category, amount, description):
    transactions = load_transactions()

    # If no transactions are recorded, the new one is assigned ID = 1
    # Else, the new transaction receives the next available one.
    if transactions.empty:
        new_id = 1
    else:
        new_id = transactions["ID"].max() + 1

    # Creating dictionary containing the new transactions data
    new_transaction = {
        "ID": new_id,
        "Date": date,
        "Type": transaction_type,
        "Category": category.strip(),
        "Amount": amount,
        "Description": description.strip()
    }

    # Adds the new transaction as a new row at the bottom of table
    transactions.loc[len(transactions)] = new_transaction

    # Passes the updated table to save-function --> Updates the .CSV -file
    save_transactions(transactions)

# A function to delete transactions
def delete_transaction(transaction_id):
    transactions = load_transactions()

    # Decides what transaction to delete based on ID
    # If False, the row is deleted
    transactions = transactions[
        transactions["ID"] != transaction_id
    ]

    # Save updated table to the .CSV -file
    save_transactions(transactions)
