
from database import fetch_data


# Get payment history
def get_payments():

    query = """
        SELECT P.PaymentID,
               P.BookingID,
               CONCAT(C.FName, ' ', C.LName)
                   AS CustomerName,
               P.Amount,
               P.PaymentDate,
               P.PaymentMethod
        FROM PAYMENTS AS P
        INNER JOIN BOOKINGS AS B
            ON P.BookingID = B.BookingID
        INNER JOIN CUSTOMERS AS C
            ON B.CustomerID = C.CustomerID
        ORDER BY P.PaymentDate DESC
    """

    return fetch_data(query)


# Get total revenue
def get_total_revenue():

    query = """
        SELECT COALESCE(SUM(Amount), 0)
            AS TotalRevenue
        FROM PAYMENTS
    """

    result = fetch_data(query)

    return result[0]["TotalRevenue"]


# Check if a booking has been paid
def has_payment(booking_id):

    query = """
        SELECT COUNT(*) AS Total
        FROM PAYMENTS
        WHERE BookingID = %s
    """

    result = fetch_data(query, (booking_id,))

    return result[0]["Total"] > 0
