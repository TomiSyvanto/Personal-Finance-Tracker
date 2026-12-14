import streamlit as st
from storage import load_transactions


def show_dashboard():
    st.title("Dashboard")

    transactions = load_transactions()

    if transactions.empty:
        st.info("No transactions yet.")
        return

    total_income = transactions.loc[
        transactions["Type"] == "Income", "Amount"
    ].sum()

    total_expenses = transactions.loc[
        transactions["Type"] == "Expense", "Amount"
    ].sum()

    balance = total_income - total_expenses

    st.metric("Total balance", f"€{balance:,.2f}")

