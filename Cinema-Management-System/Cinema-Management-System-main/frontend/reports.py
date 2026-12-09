
import streamlit as st
import pandas as pd
from datetime import date


def show_reports():

    st.title("Cinema Reports")
    st.write("Analyze cinema performance and sales.")
    st.caption("Live data from MySQL")

    # Get existing information
    movies = st.session_state.get("movies", [])
    customers = st.session_state.get("customers", [])
    showtimes = st.session_state.get("showtimes", [])
    bookings = st.session_state.get("bookings", [])
    payments = st.session_state.get("payments", [])

    # Helper functions
    def movie_name(movie_id):

        for movie in movies:
            if movie["MovieID"] == movie_id:
                return movie["Title"]

        return "Unknown Movie"

    def customer_name(customer_id):

        for customer in customers:
            if customer["CustomerID"] == customer_id:
                return (
                    customer["FirstName"] + " "
                    + customer["LastName"]
                )

        return "Unknown Customer"

    def get_showtime(showtime_id):

        for item in showtimes:
            if item["ShowtimeID"] == showtime_id:
                return item

        return None

    # Report filters
    st.subheader("Report Filters")
    st.caption("Date range applies to booking dates.")

    col1, col2, col3 = st.columns(3)

    with col1:
        start_date = st.date_input(
            "Start Date",
            value=date.today().replace(day=1)
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=date.today()
        )

    with col3:

        movie_options = {
            0: "All Movies"
        }

        for movie in movies:
            movie_options[movie["MovieID"]] = movie["Title"]

        selected_movie = st.selectbox(
            "Movie",
            list(movie_options.keys()),
            format_func=lambda x: movie_options[x]
        )

    if start_date > end_date:
        st.error("Start date cannot be after end date.")
        return

    # Filter bookings
    filtered_bookings = []

    for booking in bookings:

        if not (
            start_date <= booking["BookingDate"] <= end_date
        ):
            continue

        showtime = get_showtime(booking["ShowtimeID"])

        if selected_movie != 0:

            if showtime is None:
                continue

            if showtime["MovieID"] != selected_movie:
                continue

        filtered_bookings.append(booking)

    active_bookings = [
        b for b in filtered_bookings
        if b["Status"] != "Cancelled"
    ]

    booking_ids = [
        b["BookingID"] for b in active_bookings
    ]

    filtered_payments = [
        p for p in payments
        if p["BookingID"] in booking_ids
    ]

    # Calculate statistics
    revenue = sum(
        p["Amount"] for p in filtered_payments
    )

    tickets = sum(
        len(b["Seats"]) for b in active_bookings
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"${revenue:.2f}",
        border=True
    )

    col2.metric(
        "Active Bookings",
        len(active_bookings),
        border=True
    )

    col3.metric(
        "Tickets Reserved",
        tickets,
        border=True
    )

    col4.metric(
        "Completed Payments",
        len(filtered_payments),
        border=True
    )

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "Sales Report",
        "Movie Popularity",
        "Booking Report",
        "Screen Occupancy"
    ])

    # SALES REPORT
    with tab1:

        st.subheader("Revenue by Payment Method")

        sales = {}

        for payment in filtered_payments:

            method = payment["PaymentMethod"]

            if method not in sales:
                sales[method] = 0

            sales[method] += payment["Amount"]

        if sales:

            sales_data = pd.DataFrame({
                "Payment Method": list(sales.keys()),
                "Revenue": list(sales.values())
            })

            st.bar_chart(
                sales_data,
                x="Payment Method",
                y="Revenue",
                color="#E50914"
            )

            st.dataframe(
                sales_data,
                hide_index=True
            )

        else:
            st.info("No sales found for these filters.")

    # MOVIE POPULARITY
    with tab2:

        st.subheader("Most Popular Movies")

        popularity = {}

        for booking in active_bookings:

            showtime = get_showtime(
                booking["ShowtimeID"]
            )

            if showtime is None:
                continue

            title = movie_name(showtime["MovieID"])

            if title not in popularity:
                popularity[title] = 0

            popularity[title] += len(booking["Seats"])

        if popularity:

            movie_data = pd.DataFrame({
                "Movie": list(popularity.keys()),
                "Tickets Reserved": list(popularity.values())
            })

            movie_data = movie_data.sort_values(
                "Tickets Reserved",
                ascending=False
            )

            st.bar_chart(
                movie_data,
                x="Movie",
                y="Tickets Reserved",
                color="#E50914"
            )

            st.dataframe(movie_data, hide_index=True)

        else:
            st.info("No ticket reservations found.")

    # BOOKING REPORT
    with tab3:

        st.subheader("Booking History Report")

        status = st.selectbox(
            "Booking Status",
            ["All", "Pending", "Paid", "Cancelled"]
        )

        results = []

        for booking in filtered_bookings:

            if status != "All":
                if booking["Status"] != status:
                    continue

            showtime = get_showtime(
                booking["ShowtimeID"]
            )

            title = "Unknown Movie"

            if showtime is not None:
                title = movie_name(showtime["MovieID"])

            results.append({
                "Booking ID": booking["BookingID"],
                "Customer": customer_name(
                    booking["CustomerID"]
                ),
                "Movie": title,
                "Date": booking["BookingDate"],
                "Tickets": len(booking["Seats"]),
                "Total": booking["TotalAmount"],
                "Status": booking["Status"]
            })

        if results:

            report = pd.DataFrame(results)

            st.dataframe(report, hide_index=True)

            csv = report.to_csv(index=False)

            st.download_button(
                "Download Report (CSV)",
                data=csv,
                file_name="booking_report.csv",
                mime="text/csv"
            )

        else:
            st.info("No bookings found.")

    # SCREEN OCCUPANCY
    with tab4:

        st.subheader("Occupancy by Showtime")

        st.caption(
            "Occupancy uses all active reservations "
            "for each showtime in the selected show-date range."
        )

        results = []

        for showtime in showtimes:

            if not (
                start_date <= showtime["ShowDate"] <= end_date
            ):
                continue

            if selected_movie != 0:
                if showtime["MovieID"] != selected_movie:
                    continue

            reserved = sum(
                len(b["Seats"])
                for b in bookings
                if b["ShowtimeID"] == showtime["ShowtimeID"]
                and b["Status"] != "Cancelled"
            )

            # Screen capacity from MySQL
            capacity = next(
                (s["Capacity"] for s in st.session_state.screens
                 if s["ScreenID"] == showtime["ScreenID"]),
                1
            )

            occupancy = reserved / capacity

            results.append({
                "Movie": movie_name(showtime["MovieID"]),
                "Screen": showtime["ScreenID"],
                "Date": showtime["ShowDate"],
                "Reserved Seats": reserved,
                "Capacity": capacity,
                "Occupancy": occupancy
            })

        if results:

            for item in results:

                with st.container(border=True):

                    st.write(
                        f"{item['Movie']} | "
                        f"Screen {item['Screen']}"
                    )

                    st.caption(str(item["Date"]))

                    st.progress(
                        min(item["Occupancy"], 1.0)
                    )

                    st.caption(
                        f"{item['Reserved Seats']}/"
                        f"{item['Capacity']} seats reserved | "
                        f"{item['Occupancy']:.1%}"
                    )

        else:
            st.info("No showtimes found.")
