
import streamlit as st
from datetime import datetime

from payment_transactions import register_payment


def show_payments():

    st.title("Payments Management")
    st.write("Manage cinema payments and transactions.")
    st.caption("Live data from MySQL")

    # Get existing information
    bookings = st.session_state.get("bookings", [])
    customers = st.session_state.get("customers", [])

    payments = st.session_state.payments

    # Get customer name
    def customer_name(customer_id):

        for customer in customers:

            if customer["CustomerID"] == customer_id:

                return (
                    customer["FirstName"] + " "
                    + customer["LastName"]
                )

        return "Unknown Customer"

    # Get pending bookings
    pending_bookings = [
        b for b in bookings
        if b["Status"] == "Pending"
    ]

    # Calculate revenue
    total_revenue = sum(
        p["Amount"] for p in payments
    )

    pending_amount = sum(
        b["TotalAmount"] for b in pending_bookings
    )

    # Statistics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        f"${total_revenue:.2f}",
        border=True
    )

    col2.metric(
        "Completed Payments",
        len(payments),
        border=True
    )

    col3.metric(
        "Pending Amount",
        f"${pending_amount:.2f}",
        border=True
    )

    st.divider()

    if st.session_state.pop("payment_success", False):
        st.success("Payment registered successfully!")

    # Navigation tabs
    tab1, tab2, tab3 = st.tabs([
        "Payment History",
        "Register Payment",
        "Pending Payments"
    ])

    # PAYMENT HISTORY
    with tab1:

        st.subheader("Transaction History")

        if payments:

            st.dataframe(
                payments,
                hide_index=True
            )

        else:
            st.info("No payments registered.")

    # REGISTER PAYMENT
    with tab2:

        st.subheader("Register New Payment")

        if pending_bookings:

            booking_id = st.selectbox(
                "Select Booking",
                [b["BookingID"] for b in pending_bookings]
            )

            selected = next(
                b for b in pending_bookings
                if b["BookingID"] == booking_id
            )

            st.divider()

            with st.container(border=True):

                st.subheader("Booking Summary")

                st.write(
                    "Booking ID:",
                    selected["BookingID"]
                )

                st.write(
                    "Customer:",
                    customer_name(selected["CustomerID"])
                )

                st.write(
                    "Seats:",
                    ", ".join(selected["Seats"])
                )

                st.metric(
                    "Amount Due",
                    f"${selected['TotalAmount']:.2f}"
                )

            with st.form("register_payment"):

                method = st.selectbox(
                    "Payment Method",
                    [
                        "Credit Card",
                        "Debit Card",
                        "Cash"
                    ]
                )

                confirm = st.checkbox(
                    "Confirm payment received."
                )

                submitted = st.form_submit_button(
                    "Process Payment",
                    type="primary"
                )

                if submitted:

                    if not confirm:

                        st.error(
                            "Please confirm the payment."
                        )

                    elif any(
                        p["BookingID"] == booking_id
                        for p in payments
                    ):

                        st.error(
                            "This booking is already paid."
                        )

                    else:

                        try:
                            # Inserts the payment and sets the
                            # booking status to 'Paid' (one transaction)
                            register_payment(booking_id, method)

                            st.session_state.payment_success = True
                            st.rerun()

                        except Exception as error:
                            st.error(f"Payment error: {error}")

        else:

            st.info("No pending bookings available.")

    # PENDING PAYMENTS
    with tab3:

        st.subheader("Outstanding Payments")

        results = []

        for booking in pending_bookings:

            results.append({
                "BookingID": booking["BookingID"],
                "Customer": customer_name(
                    booking["CustomerID"]
                ),
                "Seats": ", ".join(booking["Seats"]),
                "Amount Due": booking["TotalAmount"],
                "Status": booking["Status"]
            })

        if results:
            st.dataframe(results, hide_index=True)

        else:
            st.success("There are no pending payments.")
