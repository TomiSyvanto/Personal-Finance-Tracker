import streamlit as st

st.set_page_config(
    page_title="Personal Finance Tracker",
    page_icon="💰",
    layout="wide"
)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Dashboard", "Transactions", "Budget"]
)

if page == "Dashboard":
    st.title("Dashboard")

elif page == "Transactions":
    st.title("Transactions")

elif page == "Budget":
    st.title("Budget")