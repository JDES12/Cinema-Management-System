
from database import fetch_data


# Get seats and availability for a showtime
def get_available_seats(showtime_id):

    query = """
        SELECT S.SeatID,
               S.RowLetter,
               S.SeatNumber,
               CASE
                   WHEN EXISTS (
                       SELECT 1
                       FROM BOOKING_SEAT AS BS
                       INNER JOIN BOOKINGS AS B
                           ON BS.BookingID = B.BookingID
                       WHERE BS.SeatID = S.SeatID
                         AND BS.ShowTimeID = ST.ShowTimeID
                         AND B.Status <> 'Cancelled'
                   )
                   THEN 'Reserved'
                   ELSE 'Available'
               END AS SeatStatus
        FROM SEATS AS S
        INNER JOIN SHOWTIMES AS ST
            ON S.ScreenID = ST.ScreenID
        WHERE ST.ShowTimeID = %s
        ORDER BY S.RowLetter, S.SeatNumber
    """

    return fetch_data(query, (showtime_id,))
