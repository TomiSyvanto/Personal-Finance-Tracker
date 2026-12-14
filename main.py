import streamlit as st

from views.dashboard import show_dashboard
from views.transactions import show_transactions


st.set_page_config(
    page_title="Personal Finance Tracker",
    page_icon="💰",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Dashboard", "Transactions"]
)

if page == "Dashboard":
    show_dashboard()

elif page == "Transactions":
    show_transactions()