
from database import fetch_data


# Dashboard statistics
def get_dashboard_stats():

    query = """
        SELECT
            (SELECT COUNT(*)
             FROM MOVIES) AS TotalMovies,

            (SELECT COUNT(*)
             FROM SHOWTIMES) AS TotalShowtimes,

            (SELECT COUNT(*)
             FROM CUSTOMERS) AS TotalCustomers,

            (SELECT COUNT(*)
             FROM BOOKINGS
             WHERE Status <> 'Cancelled')
                 AS ActiveBookings,

            (SELECT COALESCE(SUM(Amount), 0)
             FROM PAYMENTS) AS TotalRevenue,

            (SELECT COUNT(*)
             FROM BOOKINGS
             WHERE Status = 'Pending')
                 AS PendingPayments,

            (SELECT COUNT(*)
             FROM BOOKING_SEAT AS BS
             INNER JOIN BOOKINGS AS B
                 ON BS.BookingID = B.BookingID
             WHERE B.Status <> 'Cancelled')
                 AS TicketsReserved
    """

    result = fetch_data(query)

    return result[0]


# Get recent bookings
def get_recent_bookings():

    query = """
        SELECT B.BookingID,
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
                 C.FName,
                 C.LName,
                 B.BookingDate,
                 B.Status
        ORDER BY B.BookingDate DESC,
                 B.BookingID DESC
        LIMIT 5
    """

    return fetch_data(query)


# Get paid tickets by date
def get_daily_ticket_sales():

    query = """
        SELECT DATE(P.PaymentDate) AS SaleDate,
               COUNT(BS.SeatID) AS Tickets
        FROM PAYMENTS AS P
        INNER JOIN BOOKINGS AS B
            ON P.BookingID = B.BookingID
        INNER JOIN BOOKING_SEAT AS BS
            ON B.BookingID = BS.BookingID
        WHERE B.Status = 'Paid'
        GROUP BY DATE(P.PaymentDate)
        ORDER BY SaleDate
    """

    return fetch_data(query)

