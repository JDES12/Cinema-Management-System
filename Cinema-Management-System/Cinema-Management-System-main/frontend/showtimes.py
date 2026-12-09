
import streamlit as st
from datetime import date, time, datetime, timedelta

from showtime_queries import add_showtime, update_showtime, delete_showtime


def show_showtimes():

    st.title("Showtimes Management")
    st.write("Manage movie schedules and ticket prices.")
    st.caption("Live data from MySQL")

    movies = st.session_state.movies
    showtimes = st.session_state.showtimes
    bookings = st.session_state.bookings

    # Screens registered in MySQL (theater + screen number)
    screens = {
        s["ScreenID"]:
            f"{s['TheaterName']} - Screen {s['ScreenNumber']}"
        for s in st.session_state.screens
    }

    def movie_name(movie_id):

        for movie in movies:
            if movie["MovieID"] == movie_id:
                return movie["Title"]

        return "Movie unavailable"

    def has_bookings(showtime_id):

        return any(
            b["ShowtimeID"] == showtime_id
            for b in bookings
        )

    def has_conflict(movie_id, screen_id, day,
                     start_time, excluded_id=None):

        movie = next(
            m for m in movies
            if m["MovieID"] == movie_id
        )

        start = datetime.combine(day, start_time)
        end = start + timedelta(minutes=movie["Duration"])

        for item in showtimes:

            if item["ShowtimeID"] == excluded_id:
                continue

            if item["ScreenID"] != screen_id:
                continue

            old_movie = next(
                (m for m in movies
                 if m["MovieID"] == item["MovieID"]),
                None
            )

            if old_movie is None:
                continue

            old_start = datetime.combine(
                item["ShowDate"],
                item["StartTime"]
            )

            old_end = old_start + timedelta(
                minutes=old_movie["Duration"]
            )

            if start < old_end and old_start < end:
                return True

        return False

    # Statistics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Showtimes",
        len(showtimes),
        border=True
    )

    col2.metric(
        "Available Screens",
        len(screens),
        border=True
    )

    col3.metric(
        "Today's Showtimes",
        sum(
            s["ShowDate"] == date.today()
            for s in showtimes
        ),
        border=True
    )

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "View Showtimes",
        "Add Showtime",
        "Edit Showtime",
        "Delete Showtime"
    ])

    # READ
    with tab1:

        st.subheader("Showtime Schedule")

        filter_date = st.date_input(
            "Filter by date",
            value=None
        )

        results = []

        for item in showtimes:

            if filter_date is not None:
                if item["ShowDate"] != filter_date:
                    continue

            results.append({
                "ShowtimeID": item["ShowtimeID"],
                "Movie": movie_name(item["MovieID"]),
                "Screen": screens[item["ScreenID"]],
                "Date": item["ShowDate"],
                "Time": item["StartTime"].strftime("%H:%M"),
                "Price": item["BasePrice"]
            })

        if results:
            st.dataframe(results, hide_index=True)
        else:
            st.info("No showtimes found.")

    # CREATE
    with tab2:

        st.subheader("Add New Showtime")

        if not movies:

            st.warning("Add a movie first.")

        else:

            with st.form("add_showtime"):

                movie_id = st.selectbox(
                    "Movie",
                    [m["MovieID"] for m in movies],
                    format_func=movie_name
                )

                screen_id = st.selectbox(
                    "Screen",
                    list(screens.keys()),
                    format_func=lambda x: screens[x]
                )

                show_date = st.date_input(
                    "Show Date",
                    value=date.today()
                )

                start_time = st.time_input(
                    "Start Time",
                    value=time(19, 0)
                )

                price = st.number_input(
                    "Ticket Price ($)",
                    min_value=0.01,
                    value=15.00,
                    step=0.50
                )

                submitted = st.form_submit_button(
                    "Save Showtime",
                    type="primary"
                )

                if submitted:

                    if has_conflict(
                        movie_id,
                        screen_id,
                        show_date,
                        start_time
                    ):

                        st.error(
                            "This screen already has a "
                            "movie during this time."
                        )

                    else:

                        try:
                            add_showtime(
                                movie_id,
                                screen_id,
                                show_date,
                                start_time,
                                price
                            )
                            st.rerun()

                        except Exception as error:
                            st.error(f"Database error: {error}")

    # UPDATE
    with tab3:

        st.subheader("Edit Showtime")

        if showtimes and movies:

            selected_id = st.selectbox(
                "Select Showtime",
                [s["ShowtimeID"] for s in showtimes],
                format_func=lambda x: f"Showtime #{x}",
                key="edit_showtime"
            )

            selected = next(
                s for s in showtimes
                if s["ShowtimeID"] == selected_id
            )

            if has_bookings(selected_id):

                st.warning(
                    "Cannot modify a showtime "
                    "with associated bookings."
                )

            else:

                movie_ids = [
                    m["MovieID"] for m in movies
                ]

                movie_index = movie_ids.index(
                    selected["MovieID"]
                ) if selected["MovieID"] in movie_ids else 0

                with st.form(f"edit_showtime_{selected_id}"):

                    movie_id = st.selectbox(
                        "Movie",
                        movie_ids,
                        index=movie_index,
                        format_func=movie_name
                    )

                    screen_id = st.selectbox(
                        "Screen",
                        list(screens.keys()),
                        index=list(screens.keys()).index(
                            selected["ScreenID"]
                        ),
                        format_func=lambda x: screens[x]
                    )

                    show_date = st.date_input(
                        "Show Date",
                        value=selected["ShowDate"]
                    )

                    start_time = st.time_input(
                        "Start Time",
                        value=selected["StartTime"]
                    )

                    price = st.number_input(
                        "Ticket Price ($)",
                        min_value=0.01,
                        value=selected["BasePrice"],
                        step=0.50
                    )

                    updated = st.form_submit_button(
                        "Update Showtime",
                        type="primary"
                    )

                    if updated:

                        if has_conflict(
                            movie_id,
                            screen_id,
                            show_date,
                            start_time,
                            selected_id
                        ):

                            st.error("Schedule conflict.")

                        else:

                            try:
                                update_showtime(
                                    selected_id,
                                    movie_id,
                                    screen_id,
                                    show_date,
                                    start_time,
                                    price
                                )
                                st.rerun()

                            except Exception as error:
                                st.error(f"Database error: {error}")

        else:
            st.info("No showtimes available.")

    # DELETE
    with tab4:

        st.subheader("Delete Showtime")

        if showtimes:

            selected_id = st.selectbox(
                "Select Showtime",
                [s["ShowtimeID"] for s in showtimes],
                format_func=lambda x: f"Showtime #{x}",
                key="delete_showtime"
            )

            if has_bookings(selected_id):

                st.warning(
                    "Cannot delete this showtime "
                    "because it has associated bookings."
                )

            else:

                confirm = st.checkbox(
                    "I confirm that I want to delete this showtime.",
                    key=f"confirm_showtime_{selected_id}"
                )

                if st.button(
                    "Delete Showtime",
                    disabled=not confirm
                ):

                    try:
                        delete_showtime(selected_id)
                        st.rerun()

                    except Exception as error:
                        st.error(f"Database error: {error}")

        else:
            st.info("No showtimes available.")
