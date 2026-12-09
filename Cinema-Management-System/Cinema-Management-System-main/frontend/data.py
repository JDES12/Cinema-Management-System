
import streamlit as st
from datetime import datetime, timedelta, time

from movie_queries import get_movies
from customer_queries import get_customers
from showtime_queries import get_showtimes
from booking_queries import get_bookings, get_booking_seats
from payment_queries import get_payments
from theater_queries import get_screens


def to_time(value):

   
    if isinstance(value, timedelta):
        return (datetime.min + value).time()

    return value


def to_date(value):

   
    if isinstance(value, datetime):
        return value.date()

    return value


def initialize_data():

   

    st.session_state.movies = [
        {
            "MovieID": m["MovieID"],
            "Title": m["Title"],
            "Duration": int(m["Duration"]),
            "Rating": m["Rating"],
            "ReleaseDate": m["ReleaseDate"]
        }
        for m in get_movies()
    ]

    st.session_state.customers = [
        {
            "CustomerID": c["CustomerID"],
            "FirstName": c["FirstName"],
            "LastName": c["LastName"],
            "Email": c["Email"],
            "Phone": c["Phone"] or ""
        }
        for c in get_customers()
    ]

    st.session_state.screens = get_screens()

    st.session_state.showtimes = [
        {
            "ShowtimeID": s["ShowtimeID"],
            "MovieID": s["MovieID"],
            "ScreenID": s["ScreenID"],
            "ShowDate": s["ShowDate"],
            "StartTime": to_time(s["StartTime"]),
            "BasePrice": float(s["BasePrice"])
        }
        for s in get_showtimes()
    ]

    bookings = []

    for b in get_bookings():

        seats = get_booking_seats(b["BookingID"])

        bookings.append({
            "BookingID": b["BookingID"],
            "CustomerID": b["CustomerID"],
            # A booking belongs to one showtime
            "ShowtimeID": seats[0]["ShowtimeID"] if seats else None,
            "BookingDate": to_date(b["BookingDate"]),
            "Seats": [
                f"{s['RowLetter']}{s['SeatNumber']}" for s in seats
            ],
            "TotalAmount": float(b["TotalAmount"]),
            "Status": b["Status"]
        })

    st.session_state.bookings = bookings

    st.session_state.payments = [
        {
            "PaymentID": p["PaymentID"],
            "BookingID": p["BookingID"],
            "Customer": p["CustomerName"],
            "Amount": float(p["Amount"]),
            "PaymentMethod": p["PaymentMethod"],
            "PaymentDate": p["PaymentDate"].strftime("%Y-%m-%d %H:%M"),
            "Status": "Completed"
        }
        for p in get_payments()
    ]
