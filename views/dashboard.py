# This file manages the app dashboard

import streamlit as st
from storage import load_transactions
import pandas as pd
import calendar
import plotly.express as px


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

    st.subheader("Monthly overview")

    transactions["Date"] = pd.to_datetime(transactions["Date"])

    years = sorted(transactions["Date"].dt.year.unique(), reverse=True)

    col1, col2 = st.columns(2)

    with col1:
        selected_year = st.selectbox("Year", years)

    with col2:
        selected_month = st.selectbox(
            "Month",
            range(1, 13),
            format_func=lambda month: calendar.month_name[month]
        )

    monthly_transactions = transactions[
        (transactions["Date"].dt.year == selected_year) &
        (transactions["Date"].dt.month == selected_month)
    ]

    monthly_income = monthly_transactions.loc[
        monthly_transactions["Type"] == "Income", "Amount"
    ].sum()

    monthly_expenses = monthly_transactions.loc[
        monthly_transactions["Type"] == "Expense", "Amount"
    ].sum()

    monthly_savings = monthly_income - monthly_expenses

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Income", f"€{monthly_income:,.2f}")

    with col2:
        st.metric("Expenses", f"€{monthly_expenses:,.2f}")

    with col3:
        st.metric("Savings", f"€{monthly_savings:,.2f}")

    st.subheader("Expenses by category")

    expenses = monthly_transactions[
        monthly_transactions["Type"] == "Expense"
    ]

    if expenses.empty:
        st.info("No expenses for the selected month.")

    else:
        category_totals = expenses.groupby(
            "Category"
        )["Amount"].sum().reset_index()

        fig = px.pie(
            category_totals,
            names="Category",
            values="Amount",
            hole=0.4
        )

        st.plotly_chart(fig, width="stretch")

