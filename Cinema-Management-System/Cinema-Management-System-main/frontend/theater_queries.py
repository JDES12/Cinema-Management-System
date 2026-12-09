
from database import fetch_data


# Get all theaters
def get_theaters():

    query = """
        SELECT TheaterID,
               Name,
               City,
               Address
        FROM THEATERS
        ORDER BY Name
    """

    return fetch_data(query)


# Get all screens with theater information
def get_screens():

    query = """
        SELECT S.ScreenID,
               S.TheaterID,
               S.ScreenNumber,
               S.Capacity,
               T.Name AS TheaterName
        FROM SCREENS AS S
        INNER JOIN THEATERS AS T
            ON S.TheaterID = T.TheaterID
        ORDER BY T.Name, S.ScreenNumber
    """

    return fetch_data(query)


# Get screens from a specific theater
def get_screens_by_theater(theater_id):

    query = """
        SELECT ScreenID,
               ScreenNumber,
               Capacity
        FROM SCREENS
        WHERE TheaterID = %s
        ORDER BY ScreenNumber
    """

    return fetch_data(query, (theater_id,))


# Get seats from a specific screen
def get_seats(screen_id):

    query = """
        SELECT SeatID,
               ScreenID,
               RowLetter,
               SeatNumber
        FROM SEATS
        WHERE ScreenID = %s
        ORDER BY RowLetter, SeatNumber
    """

    return fetch_data(query, (screen_id,))

