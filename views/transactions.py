import streamlit as st


def show_transactions():
    st.title("Transactions")

    st.subheader("Add a transaction")

    with st.form("transaction_form"):
        date = st.date_input("Date")

        transaction_type = st.selectbox(
            "Transaction type",
            ["Income", "Expense"]
        )

        category = st.text_input("Category")

        amount = st.number_input(
            "Amount (€)",
            min_value=0.0,
            step=0.01,
            format="%.2f"
        )

        description = st.text_input("Description")

        submitted = st.form_submit_button("Add transaction")

        if submitted:
            st.success("Form submitted successfully!")