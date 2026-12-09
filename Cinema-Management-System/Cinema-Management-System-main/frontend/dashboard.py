
import streamlit as st
import pandas as pd


def show_dashboard():

    st.title("Dashboard")
    st.write("Welcome to CineManager!")
    st.caption("Cinema Management System | Live data from MySQL")

    # Get application data
    movies = st.session_state.movies
    customers = st.session_state.customers
    showtimes = st.session_state.showtimes
    bookings = st.session_state.bookings
    payments = st.session_state.payments

    active_bookings = [
        b for b in bookings
        if b["Status"] != "Cancelled"
    ]

    revenue = sum(p["Amount"] for p in payments)

    # Statistics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Movies",
        len(movies),
        border=True
    )

    col2.metric(
        "Showtimes",
        len(showtimes),
        border=True
    )

    col3.metric(
        "Active Bookings",
        len(active_bookings),
        border=True
    )

    col4.metric(
        "Total Revenue",
        f"${revenue:.2f}",
        border=True
    )

    st.divider()

    # Additional statistics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Customers",
        len(customers),
        border=True
    )

    col2.metric(
        "Tickets Reserved",
        sum(len(b["Seats"]) for b in active_bookings),
        border=True
    )

    col3.metric(
        "Pending Payments",
        sum(b["Status"] == "Pending" for b in bookings),
        border=True
    )

    st.divider()

    # Movie catalog
    st.subheader("Movie Catalog")

    if movies:

        columns = st.columns(3)

        for i, movie in enumerate(movies):

            with columns[i % 3]:

                with st.container(border=True):

                    st.subheader(movie["Title"])

                    st.write(
                        f"{movie['Duration']} minutes"
                    )

                    st.caption(
                        f"Rating: {movie['Rating']}"
                    )

    else:
        st.info("No movies registered.")

    st.divider()

    # Ticket sales chart
    st.subheader("Paid Tickets by Date")

    daily_sales = {}

    for payment in payments:

        booking = next(
            (
                b for b in bookings
                if b["BookingID"] == payment["BookingID"]
                and b["Status"] == "Paid"
            ),
            None
        )

        if booking is not None:

            day = payment["PaymentDate"][:10]

            daily_sales[day] = (
                daily_sales.get(day, 0)
                + len(booking["Seats"])
            )

    if daily_sales:

        sales_data = pd.DataFrame({
            "Date": sorted(daily_sales.keys()),
            "Tickets": [
                daily_sales[d]
                for d in sorted(daily_sales.keys())
            ]
        })

        st.bar_chart(
            sales_data,
            x="Date",
            y="Tickets",
            color="#E50914"
        )

    else:
        st.info("No ticket sales registered.")

    st.divider()

    # Recent bookings
    st.subheader("Recent Bookings")

    results = []

    for booking in sorted(
        bookings,
        key=lambda b: b["BookingID"],
        reverse=True
    )[:5]:

        customer = next(
            (
                c for c in customers
                if c["CustomerID"] == booking["CustomerID"]
            ),
            None
        )

        customer_name = "Unknown Customer"

        if customer is not None:
            customer_name = (
                customer["FirstName"] + " "
                + customer["LastName"]
            )

        results.append({
            "Booking ID": booking["BookingID"],
            "Customer": customer_name,
            "Seats": ", ".join(booking["Seats"]),
            "Total": f"${booking['TotalAmount']:.2f}",
            "Status": booking["Status"]
        })

    if results:
        st.dataframe(results, hide_index=True)

    else:
        st.info("No bookings registered.")
