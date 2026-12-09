
import streamlit as st
from datetime import date

from theater_queries import get_seats
from booking_transactions import create_booking, cancel_booking


def show_bookings():

    st.title("Bookings Management")
    st.write("Create and manage cinema reservations.")
    st.caption("Live data from MySQL")

    # Get existing information
    movies = st.session_state.get("movies", [])
    customers = st.session_state.get("customers", [])
    showtimes = st.session_state.get("showtimes", [])

    bookings = st.session_state.bookings

    # Get movie title
    def movie_name(movie_id):

        for movie in movies:
            if movie["MovieID"] == movie_id:
                return movie["Title"]

        return "Unknown Movie"

    # Get customer name
    def customer_name(customer_id):

        for customer in customers:

            if customer["CustomerID"] == customer_id:

                return (
                    customer["FirstName"] + " "
                    + customer["LastName"]
                )

        return "Unknown Customer"

    # Get showtime information
    def showtime_name(showtime_id):

        for item in showtimes:

            if item["ShowtimeID"] == showtime_id:

                title = movie_name(item["MovieID"])

                screen = next(
                    (s for s in st.session_state.screens
                     if s["ScreenID"] == item["ScreenID"]),
                    None
                )

                screen_label = (
                    f"{screen['TheaterName']} - Screen {screen['ScreenNumber']}"
                    if screen else f"Screen {item['ScreenID']}"
                )

                return (
                    f"{title} | "
                    f"{screen_label} | "
                    f"{item['ShowDate']} | "
                    f"{item['StartTime'].strftime('%H:%M')}"
                )

        return "Unknown Showtime"

    # Statistics
    active_bookings = [
        b for b in bookings
        if b["Status"] != "Cancelled"
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Active Bookings",
        len(active_bookings),
        border=True
    )

    col2.metric(
        "Tickets Reserved",
        sum(len(b["Seats"]) for b in active_bookings),
        border=True
    )

    total_value = sum(
        b["TotalAmount"] for b in active_bookings
    )

    col3.metric(
        "Booking Value",
        f"${total_value:.2f}",
        border=True
    )

    st.divider()

    tab1, tab2, tab3 = st.tabs([
        "View Bookings",
        "New Booking",
        "Cancel Booking"
    ])

    # READ
    with tab1:

        st.subheader("Booking History")

        results = []

        for booking in bookings:

            results.append({
                "BookingID": booking["BookingID"],
                "Customer": customer_name(
                    booking["CustomerID"]
                ),
                "Showtime": showtime_name(
                    booking["ShowtimeID"]
                ),
                "Seats": ", ".join(booking["Seats"]),
                "BookingDate": booking["BookingDate"],
                "Total": f"${booking['TotalAmount']:.2f}",
                "Status": booking["Status"]
            })

        if results:
            st.dataframe(results, hide_index=True)
        else:
            st.info("No bookings available.")

    # CREATE
    with tab2:

        st.subheader("Create New Booking")

        if not customers or not showtimes:

            st.warning(
                "Register customers and showtimes first."
            )

        else:

            customer_id = st.selectbox(
                "Select Customer",
                [c["CustomerID"] for c in customers],
                format_func=customer_name
            )

            showtime_id = st.selectbox(
                "Select Showtime",
                [s["ShowtimeID"] for s in showtimes],
                format_func=showtime_name
            )

            selected_showtime = next(
                s for s in showtimes
                if s["ShowtimeID"] == showtime_id
            )

            price = selected_showtime["BasePrice"]

            # Find reserved seats for this showtime
            occupied = []

            for booking in active_bookings:

                if booking["ShowtimeID"] == showtime_id:
                    occupied.extend(booking["Seats"])

            st.divider()
            st.subheader("Select Your Seats")

            st.markdown(
                "<h3 style='text-align:center;"
                "background-color:#333333;"
                "padding:10px;border-radius:8px;'>"
                "SCREEN</h3>",
                unsafe_allow_html=True
            )

            st.caption(
                "Available: Green | "
                "Selected: Red | "
                "Reserved: Gray"
            )

            # Store selected seats separately
            # for each showtime
            selection_key = f"seats_{showtime_id}"

            if selection_key not in st.session_state:
                st.session_state[selection_key] = []

            selected_seats = st.session_state[selection_key]

            # Remove seats that are no longer available
            selected_seats[:] = [
                seat for seat in selected_seats
                if seat not in occupied
            ]

            # Seats of the screen where this showtime plays (from MySQL)
            seat_rows = {}
            seat_ids = {}

            for s in get_seats(selected_showtime["ScreenID"]):

                label = f"{s['RowLetter']}{s['SeatNumber']}"
                seat_rows.setdefault(s["RowLetter"], []).append(label)
                seat_ids[label] = s["SeatID"]

            # Create seat layout
            for row, row_seats in seat_rows.items():

                columns = st.columns(max(len(row_seats), 6))

                for index, seat in enumerate(row_seats):

                    with columns[index]:

                        if seat in occupied:
                            label = f"⬜ {seat}"
                            disabled = True

                        elif seat in selected_seats:
                            label = f"🟥 {seat}"
                            disabled = False

                        else:
                            label = f"🟩 {seat}"
                            disabled = False

                        if st.button(
                            label,
                            key=f"{showtime_id}_{seat}",
                            disabled=disabled
                        ):

                            if seat in selected_seats:
                                selected_seats.remove(seat)

                            else:
                                selected_seats.append(seat)

                            st.rerun()

            st.divider()

            # Booking summary
            st.subheader("Booking Summary")

            total = round(len(selected_seats) * price, 2)

            with st.container(border=True):

                st.write(
                    "Customer:",
                    customer_name(customer_id)
                )

                st.write(
                    "Movie:",
                    movie_name(selected_showtime["MovieID"])
                )

                st.write(
                    "Selected Seats:",
                    ", ".join(sorted(selected_seats))
                    or "None"
                )

                st.write(
                    "Ticket Price:",
                    f"${price:.2f}"
                )

                st.metric(
                    "Total Amount",
                    f"${total:.2f}"
                )

            if st.button(
                "Confirm Booking",
                type="primary",
                disabled=not selected_seats
            ):

                try:
                    create_booking(
                        customer_id,
                        showtime_id,
                        [seat_ids[seat] for seat in selected_seats]
                    )

                    st.session_state[selection_key] = []
                    st.session_state.booking_success = True
                    st.rerun()

                except Exception as error:
                    st.error(f"Booking error: {error}")

            if st.session_state.pop(
                "booking_success", False
            ):
                st.success(
                    "Booking confirmed successfully!"
                )

    # CANCEL
    with tab3:

        st.subheader("Cancel Booking")

        pending_bookings = [
            b for b in bookings
            if b["Status"] == "Pending"
        ]

        if pending_bookings:

            booking_id = st.selectbox(
                "Select Booking",
                [b["BookingID"] for b in pending_bookings],
                key="cancel_booking"
            )

            selected = next(
                b for b in pending_bookings
                if b["BookingID"] == booking_id
            )

            st.write(
                "Customer:",
                customer_name(selected["CustomerID"])
            )

            st.write(
                "Seats:",
                ", ".join(selected["Seats"])
            )

            st.warning(
                "Cancelling will release the reserved seats."
            )

            confirm = st.checkbox(
                "I confirm that I want to cancel this booking.",
                key=f"confirm_cancel_{booking_id}"
            )

            if st.button(
                "Cancel Booking",
                disabled=not confirm
            ):

                try:
                    cancel_booking(booking_id)
                    st.rerun()

                except Exception as error:
                    st.error(f"Database error: {error}")

        else:
            st.info("No pending bookings to cancel.")
