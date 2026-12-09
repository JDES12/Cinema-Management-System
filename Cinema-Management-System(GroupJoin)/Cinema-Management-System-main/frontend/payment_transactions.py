
from database import get_connection


def register_payment(booking_id, payment_method):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        connection.start_transaction()

        # Lock the booking
        cursor.execute("""
            SELECT BookingID, Status
            FROM BOOKINGS
            WHERE BookingID = %s
            FOR UPDATE
        """, (booking_id,))

        booking = cursor.fetchone()

        if booking is None:
            raise ValueError("Booking not found.")

        if booking["Status"] != "Pending":
            raise ValueError("Booking is not pending.")

        # Prevent duplicate payments
        cursor.execute("""
            SELECT PaymentID
            FROM PAYMENTS
            WHERE BookingID = %s
            FOR UPDATE
        """, (booking_id,))

        if cursor.fetchall():
            raise ValueError("Booking already paid.")

        # Calculate total amount
        cursor.execute("""
            SELECT COALESCE(SUM(TicketPrice), 0)
                AS TotalAmount
            FROM BOOKING_SEAT
            WHERE BookingID = %s
        """, (booking_id,))

        result = cursor.fetchone()
        amount = result["TotalAmount"]

        if amount <= 0:
            raise ValueError("Invalid payment amount.")

        # Register payment
        cursor.execute("""
            INSERT INTO PAYMENTS
                (BookingID, Amount,
                 PaymentDate, PaymentMethod)
            VALUES (%s, %s, NOW(), %s)
        """, (
            booking_id,
            amount,
            payment_method
        ))

        payment_id = cursor.lastrowid

        # Update booking status
        cursor.execute("""
            UPDATE BOOKINGS
            SET Status = 'Paid'
            WHERE BookingID = %s
        """, (booking_id,))

        connection.commit()

        return payment_id

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()
