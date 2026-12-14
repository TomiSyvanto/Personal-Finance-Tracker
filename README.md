# Personal Finance Tracker

Personal Finance Tracker is a Python application for recording income and expenses in euros. It runs locally in a web browser and saves transactions on your computer. The dashboard shows your overall balance and how much you saved or overspent in a selected month.

---

## Prerequisites

- [Python 3.12](https://www.python.org/downloads/) with pip
- A modern web browser
- An internet connection to download the project and install its dependencies

The app runs locally. No account or database setup is required.

---

## Required Python Modules

- `streamlit` for the user interface
- `pandas` for transaction data and calculations
- `plotly` for the interactive expense chart

The [requirements.txt](requirements.txt) file includes these packages and their dependencies. Python already includes `calendar` and `pathlib`.

---

## Installation

Download the [project](https://github.com/TomiSyvanto/Personal-Finance-Tracker) using **Code → Download ZIP** and extract it, or clone it with GitHub Desktop.

Open a terminal in the folder containing `main.py` and `requirements.txt`. Follow the commands for your operating system.

### Windows 11

Create a virtual environment using Python 3.12.

```powershell
python -m venv .venv
```

Activate it in **PowerShell**.

```powershell
.\.venv\Scripts\Activate.ps1
```

If you use **Command Prompt** instead, run this activation command.

```bat
.venv\Scripts\activate.bat
```

> If PowerShell blocks activation, open Command Prompt in the same folder and use the command above.

### Linux and macOS

Create and activate a virtual environment in Bash or Zsh.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### Install the dependencies

With the virtual environment active, run this command on any platform.

```sh
python -m pip install -r requirements.txt
```

---

## Running the Application

From the project folder, with the virtual environment active, run the following command.

```sh
python -m streamlit run main.py
```

The app should open in your browser. If it doesn't, open the **Local URL** shown in the terminal, usually [http://localhost:8501](http://localhost:8501).

Press **Ctrl+C** in the terminal to stop the app. When you open a new terminal, activate the existing environment again before running the start command.

---

## Features

### Dashboard

- **Total balance** equals all recorded income minus all recorded expenses. Changing the selected month or year leaves this figure unchanged.
- **Monthly overview** shows income, expenses and savings for the selected month. Savings equal income minus expenses for that month. A negative value means you spent more than you earned.
- **Expenses by category** groups the month's expenses into an interactive doughnut chart. Hover over a segment to see the amount.

### Transactions

- Record income or expenses with a date, category, amount and optional description.
- Reject blank categories and amounts of zero or less.
- View saved transactions in a table and delete individual entries by ID.

## Usage

1. Select **Transactions** in the sidebar. A new installation starts with no transactions.
2. Choose a date and select **Income** or **Expense**. Enter a category and a positive amount for either type. Add a description if needed, then select **Add transaction**.
3. Check **Transaction history** for the saved entry. Use consistent category names so expenses appear together in the chart.
4. Open **Dashboard** and select the year and month of the entry. Only years with recorded transactions appear in the year menu.
5. To correct an entry, find its ID in the history table, select that ID under **Delete a transaction** and click **Delete transaction**. Deletion takes effect immediately. Add the corrected entry using the form.

### Quick test

On an empty installation, enter these three transactions with dates in the same month.

| Type | Category | Amount |
|---|---|---:|
| Income | Salary | €1,000 |
| Expense | Housing | €600 |
| Expense | Food | €150 |

Select that month on the dashboard. Income should be €1,000, expenses €750 and savings €250. The chart should show 80% Housing and 20% Food. Switch to an empty month to check that the monthly figures drop to zero while the total balance stays at €250.

## Project Structure

| File | Responsibility |
|---|---|
| [main.py](main.py) | Configures the app and calls the view selected in the sidebar. |
| [views/__init__.py](views/__init__.py) | Marks the views folder as a Python package. |
| [views/transactions.py](views/transactions.py) | Displays the form, validates entries, shows the history and handles deletion requests. |
| [views/dashboard.py](views/dashboard.py) | Calculates the balance, filters transactions by month and year, and builds the chart. |
| [storage.py](storage.py) | Loads and saves transactions, assigns IDs and removes records by ID. |
| `data/transactions.csv` | Stores local records. The app creates this file when you save your first transaction. |
| [requirements.txt](requirements.txt) | Specifies the packages installed during setup. |
| [.gitignore](.gitignore) | Excludes local CSV files, the virtual environment, IDE settings and Python cache files from Git. |

Both views use `storage.py`. When you submit a valid transaction, the Transactions view calls `add_transaction()`, which loads the existing records, assigns an ID and saves the updated table. Deleting a transaction removes the matching row and saves the remaining rows. The Dashboard calls `load_transactions()` to calculate the overall balance from the full table, then filters the rows for the monthly figures and chart.

Transactions are stored locally in the project folder. Cloning the repository does not transfer your records. Back up `data/transactions.csv` separately if you want to keep them when moving or removing the project.

## Technologies

| Technology | Role in the application |
|---|---|
| Python | Runs the application logic, input validation and calculations. |
| Streamlit | Provides the local web interface, sidebar, forms, metrics and history table. |
| pandas | Reads and writes CSV data, filters rows by date and type, and sums amounts by category. |
| Plotly Express | Creates the interactive doughnut chart from the category totals. |
| CSV | Stores the transaction records between sessions without a database server. |
| Python standard library | `pathlib` locates the data folder relative to the project. `calendar` supplies the month names. |
| Git and GitHub | Track development history and distribute the source code. |
