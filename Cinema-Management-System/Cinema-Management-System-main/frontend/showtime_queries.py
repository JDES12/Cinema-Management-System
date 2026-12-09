
from database import fetch_data, execute_query


# READ
def get_showtimes():

    query = """
        SELECT ST.ShowTimeID AS ShowtimeID,
               ST.MovieID,
               ST.ScreenID,
               ST.ShowDate,
               ST.StartTime,
               ST.Price AS BasePrice,
               M.Title AS MovieTitle,
               S.ScreenNumber,
               T.Name AS TheaterName
        FROM SHOWTIMES AS ST
        INNER JOIN MOVIES AS M
            ON ST.MovieID = M.MovieID
        INNER JOIN SCREENS AS S
            ON ST.ScreenID = S.ScreenID
        INNER JOIN THEATERS AS T
            ON S.TheaterID = T.TheaterID
        ORDER BY ST.ShowDate, ST.StartTime
    """

    return fetch_data(query)


# CREATE
def add_showtime(movie_id, screen_id,
                 show_date, start_time, price):

    query = """
        INSERT INTO SHOWTIMES
            (MovieID, ScreenID, ShowDate,
             StartTime, Price)
        VALUES (%s, %s, %s, %s, %s)
    """

    return execute_query(
        query,
        (movie_id, screen_id,
         show_date, start_time, price)
    )


# UPDATE
def update_showtime(showtime_id, movie_id,
                    screen_id, show_date,
                    start_time, price):

    query = """
        UPDATE SHOWTIMES
        SET MovieID = %s,
            ScreenID = %s,
            ShowDate = %s,
            StartTime = %s,
            Price = %s
        WHERE ShowTimeID = %s
    """

    return execute_query(
        query,
        (movie_id, screen_id, show_date,
         start_time, price, showtime_id)
    )


# DELETE
def delete_showtime(showtime_id):

    query = """
        DELETE FROM SHOWTIMES
        WHERE ShowTimeID = %s
    """

    return execute_query(query, (showtime_id,))


# Check associated bookings
def has_showtime_bookings(showtime_id):

    query = """
        SELECT COUNT(*) AS Total
        FROM BOOKING_SEAT
        WHERE ShowTimeID = %s
    """

    result = fetch_data(query, (showtime_id,))

    return result[0]["Total"] > 0
