
from database import fetch_data


# Sales report by payment method
def get_sales_report(start_date, end_date):

    query = """
        SELECT PaymentMethod,
               COUNT(*) AS TotalPayments,
               SUM(Amount) AS Revenue
        FROM PAYMENTS
        WHERE DATE(PaymentDate) BETWEEN %s AND %s
        GROUP BY PaymentMethod
        ORDER BY Revenue DESC
    """

    return fetch_data(
        query,
        (start_date, end_date)
    )


# Movie popularity report
def get_movie_popularity(start_date, end_date):

    query = """
        SELECT M.MovieID,
               M.Title,
               COUNT(BS.SeatID) AS TicketsReserved
        FROM MOVIES AS M
        INNER JOIN SHOWTIMES AS ST
            ON M.MovieID = ST.MovieID
        INNER JOIN BOOKING_SEAT AS BS
            ON ST.ShowTimeID = BS.ShowTimeID
        INNER JOIN BOOKINGS AS B
            ON BS.BookingID = B.BookingID
        WHERE B.Status <> 'Cancelled'
          AND DATE(B.BookingDate) BETWEEN %s AND %s
        GROUP BY M.MovieID, M.Title
        ORDER BY TicketsReserved DESC
    """

    return fetch_data(
        query,
        (start_date, end_date)
    )


# Booking history report
def get_booking_report(start_date, end_date):

    query = """
        SELECT B.BookingID,
               CONCAT(C.FName, ' ', C.LName)
                   AS CustomerName,
               B.BookingDate,
               B.Status,
               COUNT(BS.SeatID) AS TotalTickets,
               COALESCE(SUM(BS.TicketPrice), 0)
                   AS TotalAmount
        FROM BOOKINGS AS B
        INNER JOIN CUSTOMERS AS C
            ON B.CustomerID = C.CustomerID
        LEFT JOIN BOOKING_SEAT AS BS
            ON B.BookingID = BS.BookingID
        WHERE DATE(B.BookingDate) BETWEEN %s AND %s
        GROUP BY B.BookingID,
                 C.FName,
                 C.LName,
                 B.BookingDate,
                 B.Status
        ORDER BY B.BookingDate DESC
    """

    return fetch_data(
        query,
        (start_date, end_date)
    )


# Screen occupancy report
def get_occupancy_report(start_date, end_date):

    query = """
        SELECT ST.ShowTimeID,
               M.Title,
               T.Name AS TheaterName,
               S.ScreenNumber,
               ST.ShowDate,
               ST.StartTime,
               S.Capacity,

               COUNT(DISTINCT CASE
                   WHEN B.Status <> 'Cancelled'
                   THEN BS.SeatID
               END) AS ReservedSeats,

               ROUND(
                   COUNT(DISTINCT CASE
                       WHEN B.Status <> 'Cancelled'
                       THEN BS.SeatID
                   END) * 100.0 /
                   NULLIF(S.Capacity, 0),
                   2
               ) AS OccupancyPercentage

        FROM SHOWTIMES AS ST

        INNER JOIN MOVIES AS M
            ON ST.MovieID = M.MovieID

        INNER JOIN SCREENS AS S
            ON ST.ScreenID = S.ScreenID

        INNER JOIN THEATERS AS T
            ON S.TheaterID = T.TheaterID

        LEFT JOIN BOOKING_SEAT AS BS
            ON ST.ShowTimeID = BS.ShowTimeID

        LEFT JOIN BOOKINGS AS B
            ON BS.BookingID = B.BookingID

        WHERE ST.ShowDate BETWEEN %s AND %s

        GROUP BY ST.ShowTimeID,
                 M.Title,
                 T.Name,
                 S.ScreenNumber,
                 ST.ShowDate,
                 ST.StartTime,
                 S.Capacity

        ORDER BY OccupancyPercentage DESC
    """

    return fetch_data(
        query,
        (start_date, end_date)
    )
