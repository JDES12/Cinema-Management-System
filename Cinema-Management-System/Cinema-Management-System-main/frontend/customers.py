import streamlit as st

from customer_queries import add_customer, update_customer, delete_customer


def show_customers():

    st.title("Customers Management")
    st.write("Manage customer information.")
    st.caption("Live data from MySQL")

    customers = st.session_state.customers

    def email_exists(email, excluded_id=None):

        for customer in customers:
            if customer["CustomerID"] == excluded_id:
                continue

            if customer["Email"].lower() == email.lower():
                return True

        return False

    def customer_name(customer_id):

        for customer in customers:
            if customer["CustomerID"] == customer_id:
                return (
                    customer["FirstName"] + " "
                    + customer["LastName"]
                )

        return "Unknown Customer"

    st.metric(
        "Total Customers",
        len(customers),
        border=True
    )

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "View Customers",
        "Add Customer",
        "Edit Customer",
        "Delete Customer"
    ])

    # READ
    with tab1:

        st.subheader("Customer Directory")

        search = st.text_input("Search by name or email")

        results = []

        for customer in customers:

            full_name = (
                customer["FirstName"] + " "
                + customer["LastName"]
            )

            if (
                search.lower() in full_name.lower()
                or search.lower() in customer["Email"].lower()
            ):
                results.append(customer)

        if results:
            st.dataframe(results, hide_index=True)
        else:
            st.info("No customers found.")

    # CREATE
    with tab2:

        st.subheader("Add New Customer")

        with st.form("add_customer", clear_on_submit=True):

            first_name = st.text_input("First Name")
            last_name = st.text_input("Last Name")
            email = st.text_input("Email")
            phone = st.text_input("Phone Number")

            submitted = st.form_submit_button(
                "Save Customer",
                type="primary"
            )

            if submitted:

                if not first_name.strip() or not last_name.strip():
                    st.error("First and last names are required.")

                elif not email.strip() or "@" not in email:
                    st.error("Enter a valid email address.")

                elif email_exists(email.strip()):
                    st.error("This email is already registered.")

                else:

                    try:
                        add_customer(
                            first_name.strip(),
                            last_name.strip(),
                            email.strip(),
                            phone.strip() or None
                        )
                        st.rerun()

                    except Exception as error:
                        st.error(f"Database error: {error}")

    # UPDATE
    with tab3:

        st.subheader("Edit Customer")

        if customers:

            selected_id = st.selectbox(
                "Select Customer",
                [c["CustomerID"] for c in customers],
                format_func=customer_name,
                key="edit_customer"
            )

            selected = next(
                c for c in customers
                if c["CustomerID"] == selected_id
            )

            with st.form(f"edit_customer_{selected_id}"):

                first_name = st.text_input(
                    "First Name",
                    value=selected["FirstName"]
                )

                last_name = st.text_input(
                    "Last Name",
                    value=selected["LastName"]
                )

                email = st.text_input(
                    "Email",
                    value=selected["Email"]
                )

                phone = st.text_input(
                    "Phone Number",
                    value=selected["Phone"]
                )

                updated = st.form_submit_button(
                    "Update Customer",
                    type="primary"
                )

                if updated:

                    if not first_name.strip() or not last_name.strip():
                        st.error("First and last names are required.")

                    elif not email.strip() or "@" not in email:
                        st.error("Enter a valid email address.")

                    elif email_exists(email.strip(), selected_id):
                        st.error("This email is already registered.")

                    else:

                        try:
                            update_customer(
                                selected_id,
                                first_name.strip(),
                                last_name.strip(),
                                email.strip(),
                                phone.strip() or None
                            )
                            st.rerun()

                        except Exception as error:
                            st.error(f"Database error: {error}")

        else:
            st.info("No customers available.")

    # DELETE
    with tab4:

        st.subheader("Delete Customer")

        if customers:

            selected_id = st.selectbox(
                "Select Customer",
                [c["CustomerID"] for c in customers],
                format_func=customer_name,
                key="delete_customer"
            )

            st.warning("This action cannot be undone.")

            confirm = st.checkbox(
                "I confirm that I want to delete this customer.",
                key=f"confirm_customer_{selected_id}"
            )

            if st.button("Delete Customer", disabled=not confirm):

                bookings = st.session_state.get("bookings", [])

                has_bookings = any(
                    b["CustomerID"] == selected_id
                    for b in bookings
                )

                if has_bookings:

                    st.error(
                        "Cannot delete this customer because "
                        "they have associated bookings."
                    )

                else:

                    try:
                        delete_customer(selected_id)
                        st.rerun()

                    except Exception as error:
                        st.error(f"Database error: {error}")

        else:
            st.info("No customers available.")