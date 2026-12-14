# This file manages the transactions -page
import streamlit as st
from storage import add_transaction, load_transactions, delete_transaction

# Defining the function, title and a header
def show_transactions():
    st.title("Transactions")
    st.subheader("Add a transaction")

    # Using with-statement to group together the form parameters
    # Creating the form and calendar
    with st.form("transaction_form"):
        date = st.date_input("Date")

        # Creating a dropdown menu to choose either income or expense
        # and saving in a variable
        transaction_type = st.selectbox(
            "Transaction type",
            ["Income", "Expense"]
        )

        # Allowing user to write category and saving in a variable
        category = st.text_input("Category")

        # Allowing user input an amount of money and storing in a variable
        # Setting minimum value, step bor buttons and the format
        amount = st.number_input(
            "Amount (€)",
            min_value=0.0,
            step=0.01,
            format="%.2f"
        )

        # Storing user input of description to a variable
        description = st.text_input("Description")

        # Creates a button to submit transaction
        submitted = st.form_submit_button("Add transaction")

        # Conditional statement to prevent incorrect input
        # Preventing empty category and non-positive amount
        if submitted:
            if not category.strip():
                st.error("Please enter a category.")

            elif amount <= 0:
                st.error("Amount must be greater than zero.")

            # If input is correct, calling add_transaction from storage
            # and passing the values to that function
            else:
                add_transaction(
                    date,
                    transaction_type,
                    category,
                    amount,
                    description
                )

                st.success("Transaction added successfully!")

    # Creating visible transaction history
    st.subheader("Transaction history")

    # Storing function data from storage to a variable
    transactions = load_transactions()

    # Checking if variable has data.
    # If no --> Display message
    # If yes --> Display an interactive table of transactions
    if transactions.empty:
        st.info("No transactions yet.")
    else:
        st.dataframe(
            transactions,
            hide_index=True,
            width="stretch"
        )

        # Creating a functionality to delete transactions
        # Starting with a header
        st.subheader("Delete a transaction")

        # Creating a dropdown menu to choose a transaction ID from
        selected_id = st.selectbox(
            "Select transaction ID",
            transactions["ID"].tolist()
        )

        # A button for deleting the matching transaction
        if st.button("Delete transaction"):
            delete_transaction(selected_id)
            st.rerun()
