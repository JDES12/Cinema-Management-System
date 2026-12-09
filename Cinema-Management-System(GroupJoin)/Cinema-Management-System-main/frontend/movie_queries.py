
from database import fetch_data, execute_query


# READ
def get_movies():

    query = """
        SELECT MovieID,
               Title,
               Duration_min AS Duration,
               Rating,
               ReleaseDate
        FROM MOVIES
        ORDER BY Title
    """

    return fetch_data(query)


# CREATE
def add_movie(title, duration, rating, release_date):

    query = """
        INSERT INTO MOVIES
            (Title, Duration_min, Rating, ReleaseDate)
        VALUES (%s, %s, %s, %s)
    """

    return execute_query(
        query,
        (title, duration, rating, release_date)
    )


# UPDATE
def update_movie(movie_id, title, duration,
                 rating, release_date):

    query = """
        UPDATE MOVIES
        SET Title = %s,
            Duration_min = %s,
            Rating = %s,
            ReleaseDate = %s
        WHERE MovieID = %s
    """

    return execute_query(
        query,
        (title, duration, rating,
         release_date, movie_id)
    )


# DELETE
def delete_movie(movie_id):

    query = """
        DELETE FROM MOVIES
        WHERE MovieID = %s
    """

    return execute_query(query, (movie_id,))
