import streamlit as st
from storage import add_transaction, load_transactions, delete_transaction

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
            if not category.strip():
                st.error("Please enter a category.")

            elif amount <= 0:
                st.error("Amount must be greater than zero.")

            else:
                add_transaction(
                    date,
                    transaction_type,
                    category,
                    amount,
                    description
                )

                st.success("Transaction added successfully!")

    st.subheader("Transaction history")

    transactions = load_transactions()

    if transactions.empty:
        st.info("No transactions yet.")
    else:
        st.dataframe(
            transactions,
            hide_index=True,
            width="stretch"
        )

        st.subheader("Delete a transaction")

        selected_id = st.selectbox(
            "Select transaction ID",
            transactions["ID"].tolist()
        )

        if st.button("Delete transaction"):
            delete_transaction(selected_id)
            st.rerun()
