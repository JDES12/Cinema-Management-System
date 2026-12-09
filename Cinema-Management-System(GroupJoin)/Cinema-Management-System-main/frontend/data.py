
import streamlit as st
from datetime import date


def initialize_data():

    if "movies" not in st.session_state:
        st.session_state.movies = [
            {
                "MovieID": 1,
                "Title": "Interstellar",
                "Duration": 169,
                "Rating": "PG-13",
                "ReleaseDate": date(2014, 11, 7)
            },
            {
                "MovieID": 2,
                "Title": "Inception",
                "Duration": 148,
                "Rating": "PG-13",
                "ReleaseDate": date(2010, 7, 16)
            },
            {
                "MovieID": 3,
                "Title": "Dune: Part Two",
                "Duration": 166,
                "Rating": "PG-13",
                "ReleaseDate": date(2024, 3, 1)
            }
        ]

    if "customers" not in st.session_state:
        st.session_state.customers = [
            {
                "CustomerID": 1,
                "FirstName": "Emma",
                "LastName": "Wilson",
                "Email": "emma@example.com",
                "Phone": "604-555-0101"
            },
            {
                "CustomerID": 2,
                "FirstName": "Daniel",
                "LastName": "Lee",
                "Email": "daniel@example.com",
                "Phone": "604-555-0102"
            },
            {
                "CustomerID": 3,
                "FirstName": "Sofia",
                "LastName": "Garcia",
                "Email": "sofia@example.com",
                "Phone": "604-555-0103"
            }
        ]

    if "showtimes" not in st.session_state:
        st.session_state.showtimes = []

    if "bookings" not in st.session_state:
        st.session_state.bookings = []

    if "payments" not in st.session_state:
        st.session_state.payments = []

    # Initialize ID counters
    tables = [
        ("movies", "MovieID", "next_movie_id"),
        ("customers", "CustomerID", "next_customer_id"),
        ("showtimes", "ShowtimeID", "next_showtime_id"),
        ("bookings", "BookingID", "next_booking_id"),
        ("payments", "PaymentID", "next_payment_id")
    ]

    for table, primary_key, counter in tables:

        if counter not in st.session_state:

            records = st.session_state[table]

            st.session_state[counter] = max(
                (record[primary_key] for record in records),
                default=0
            ) + 1
