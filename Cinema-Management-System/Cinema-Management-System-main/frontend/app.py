
import streamlit as st

from data import initialize_data
from dashboard import show_dashboard
from movies import show_movies
from showtimes import show_showtimes
from customers import show_customers
from bookings import show_bookings
from payments import show_payments
from reports import show_reports


# Page configuration
st.set_page_config(
    page_title="CineManager",
    page_icon="🎬",
    layout="wide"
)

# Initialize application data
initialize_data()

# Sidebar navigation
st.sidebar.title("🎬 CineManager")
st.sidebar.caption("Cinema Administration")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Movies",
        "Showtimes",
        "Customers",
        "Bookings",
        "Payments",
        "Reports"
    ]
)

# Page navigation
if page == "Dashboard":
    show_dashboard()

elif page == "Movies":
    show_movies()

elif page == "Showtimes":
    show_showtimes()

elif page == "Customers":
    show_customers()

elif page == "Bookings":
    show_bookings()

elif page == "Payments":
    show_payments()

elif page == "Reports":
    show_reports()

# Footer
st.sidebar.divider()
st.sidebar.caption("CSIS 2300 | Team 8")
