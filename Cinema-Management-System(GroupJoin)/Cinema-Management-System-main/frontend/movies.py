
import streamlit as st
from datetime import date


def show_movies():

    st.title("Movies Management")
    st.write("Manage the cinema movie catalog.")
    st.caption("Demo Data")

    # Initialize sample data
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

    if "next_movie_id" not in st.session_state:
        st.session_state.next_movie_id = 4

    movies = st.session_state.movies

    # Statistics
    col1, col2 = st.columns(2)

    col1.metric("Total Movies", len(movies), border=True)

    average = 0

    if len(movies) > 0:
        average = sum(m["Duration"] for m in movies) / len(movies)

    col2.metric(
        "Average Duration",
        f"{average:.0f} min",
        border=True
    )

    st.divider()

    # Navigation tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "View Movies",
        "Add Movie",
        "Edit Movie",
        "Delete Movie"
    ])

    # READ
    with tab1:

        st.subheader("Movie Catalog")

        search = st.text_input("Search by movie title")

        results = []

        for movie in movies:
            if search.lower() in movie["Title"].lower():
                results.append(movie)

        if results:
            st.dataframe(results, hide_index=True)
        else:
            st.info("No movies found.")

    # CREATE
    with tab2:

        st.subheader("Add New Movie")

        with st.form("add_movie", clear_on_submit=True):

            title = st.text_input("Movie Title")

            duration = st.number_input(
                "Duration (minutes)",
                min_value=1,
                value=120
            )

            rating = st.selectbox(
                "Rating",
                ["G", "PG", "PG-13", "R", "NC-17"]
            )

            release_date = st.date_input(
                "Release Date"
            )

            submitted = st.form_submit_button(
                "Save Movie",
                type="primary"
            )

            if submitted:

                if title.strip() == "":
                    st.error("Movie title is required.")

                else:
                    new_movie = {
                        "MovieID": st.session_state.next_movie_id,
                        "Title": title.strip(),
                        "Duration": duration,
                        "Rating": rating,
                        "ReleaseDate": release_date
                    }

                    movies.append(new_movie)
                    st.session_state.next_movie_id += 1

                    st.success("Movie added successfully!")
                    st.rerun()

    # UPDATE
    with tab3:

        st.subheader("Edit Movie")

        if movies:

            selected_id = st.selectbox(
                "Select a movie",
                [m["MovieID"] for m in movies],
                format_func=lambda movie_id: next(
                    m["Title"] for m in movies
                    if m["MovieID"] == movie_id
                ),
                key="edit_movie"
            )

            selected = next(
                m for m in movies
                if m["MovieID"] == selected_id
            )

            ratings = ["G", "PG", "PG-13", "R", "NC-17"]

            with st.form(f"edit_form_{selected_id}"):

                title = st.text_input(
                    "Movie Title",
                    value=selected["Title"]
                )

                duration = st.number_input(
                    "Duration (minutes)",
                    min_value=1,
                    value=selected["Duration"]
                )

                rating = st.selectbox(
                    "Rating",
                    ratings,
                    index=ratings.index(selected["Rating"])
                )

                release_date = st.date_input(
                    "Release Date",
                    value=selected["ReleaseDate"]
                )

                updated = st.form_submit_button(
                    "Update Movie",
                    type="primary"
                )

                if updated:

                    if title.strip() == "":
                        st.error("Movie title is required.")

                    else:
                        selected["Title"] = title.strip()
                        selected["Duration"] = duration
                        selected["Rating"] = rating
                        selected["ReleaseDate"] = release_date

                        st.rerun()

        else:
            st.info("No movies available.")

 
    # DELETE
    with tab4:

        st.subheader("Delete Movie")

        if movies:

            selected_id = st.selectbox(
                "Select a movie to delete",
                [m["MovieID"] for m in movies],
                format_func=lambda movie_id: next(
                    m["Title"] for m in movies
                    if m["MovieID"] == movie_id
                ),
                key="delete_movie"
            )

            st.warning("This action cannot be undone.")

            confirm = st.checkbox(
                "I confirm that I want to delete this movie.",
                key=f"confirm_delete_{selected_id}"
            )

            if st.button("Delete Movie", disabled=not confirm):

                showtimes = st.session_state.get("showtimes", [])

                has_showtimes = any(
                    s["MovieID"] == selected_id
                    for s in showtimes
                )

                if has_showtimes:
                    st.error(
                        "Cannot delete this movie because "
                        "it has associated showtimes."
                    )

                else:
                    st.session_state.movies = [
                        m for m in movies
                        if m["MovieID"] != selected_id
                    ]

                    st.rerun()

        else:
            st.info("No movies available.")
