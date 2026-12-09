
from database import fetch_data


# Get booking history
def get_bookings():

    query = """
        SELECT B.BookingID,
               B.CustomerID,
               CONCAT(C.FName, ' ', C.LName)
                   AS CustomerName,
               B.BookingDate,
               B.Status,
               COUNT(BS.SeatID) AS TotalSeats,
               COALESCE(SUM(BS.TicketPrice), 0)
                   AS TotalAmount
        FROM BOOKINGS AS B
        INNER JOIN CUSTOMERS AS C
            ON B.CustomerID = C.CustomerID
        LEFT JOIN BOOKING_SEAT AS BS
            ON B.BookingID = BS.BookingID
        GROUP BY B.BookingID,
                 B.CustomerID,
                 C.FName,
                 C.LName,
                 B.BookingDate,
                 B.Status
        ORDER BY B.BookingID DESC
    """

    return fetch_data(query)


# Get seats associated with a booking
def get_booking_seats(booking_id):

    query = """
        SELECT BS.BookingID,
               BS.ShowTimeID AS ShowtimeID,
               BS.SeatID,
               M.Title AS MovieTitle,
               S.RowLetter,
               S.SeatNumber,
               BS.TicketPrice
        FROM BOOKING_SEAT AS BS
        INNER JOIN SEATS AS S
            ON BS.SeatID = S.SeatID
        INNER JOIN SHOWTIMES AS ST
            ON BS.ShowTimeID = ST.ShowTimeID
        INNER JOIN MOVIES AS M
            ON ST.MovieID = M.MovieID
        WHERE BS.BookingID = %s
        ORDER BY S.RowLetter, S.SeatNumber
    """

    return fetch_data(query, (booking_id,))


# Get pending bookings
def get_pending_bookings():

    query = """
        SELECT B.BookingID,
               B.CustomerID,
               B.BookingDate,
               COALESCE(SUM(BS.TicketPrice), 0)
                   AS TotalAmount
        FROM BOOKINGS AS B
        INNER JOIN BOOKING_SEAT AS BS
            ON B.BookingID = BS.BookingID
        WHERE B.Status = 'Pending'
        GROUP BY B.BookingID,
                 B.CustomerID,
                 B.BookingDate
    """

    return fetch_data(query)
