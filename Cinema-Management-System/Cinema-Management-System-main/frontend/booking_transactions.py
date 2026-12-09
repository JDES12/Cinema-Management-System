
from database import get_connection


def create_booking(customer_id, showtime_id, seat_ids):

    if not seat_ids:
        raise ValueError("Select at least one seat.")

    if len(seat_ids) != len(set(seat_ids)):
        raise ValueError("Duplicate seats selected.")

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        connection.start_transaction()

        # Lock the showtime
        cursor.execute("""
            SELECT ScreenID, Price
            FROM SHOWTIMES
            WHERE ShowTimeID = %s
            FOR UPDATE
        """, (showtime_id,))

        showtime = cursor.fetchone()

        if showtime is None:
            raise ValueError("Showtime not found.")

        screen_id = showtime["ScreenID"]
        price = showtime["Price"]

        # Validate selected seats
        for seat_id in seat_ids:

            cursor.execute("""
                SELECT SeatID
                FROM SEATS
                WHERE SeatID = %s
                  AND ScreenID = %s
            """, (seat_id, screen_id))

            if cursor.fetchone() is None:
                raise ValueError("Invalid seat.")

            # Check seat availability
            cursor.execute("""
                SELECT BS.SeatID
                FROM BOOKING_SEAT AS BS
                INNER JOIN BOOKINGS AS B
                    ON BS.BookingID = B.BookingID
                WHERE BS.ShowTimeID = %s
                  AND BS.SeatID = %s
                  AND B.Status <> 'Cancelled'
                FOR UPDATE
            """, (showtime_id, seat_id))

            if cursor.fetchall():
                raise ValueError("Seat already reserved.")

        # Create booking
        cursor.execute("""
            INSERT INTO BOOKINGS
                (CustomerID, BookingDate, Status)
            VALUES (%s, CURRENT_DATE, 'Pending')
        """, (customer_id,))

        booking_id = cursor.lastrowid

        # Insert selected seats
        for seat_id in seat_ids:

            cursor.execute("""
                INSERT INTO BOOKING_SEAT
                    (BookingID, ShowTimeID,
                     SeatID, TicketPrice)
                VALUES (%s, %s, %s, %s)
            """, (
                booking_id,
                showtime_id,
                seat_id,
                price
            ))

        connection.commit()

        return booking_id

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()


def cancel_booking(booking_id):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        connection.start_transaction()

        # Mark the booking as cancelled
        cursor.execute("""
            UPDATE BOOKINGS
            SET Status = 'Cancelled'
            WHERE BookingID = %s
              AND Status = 'Pending'
        """, (booking_id,))

        if cursor.rowcount == 0:
            raise ValueError("Only pending bookings can be cancelled.")

        # Release the reserved seats so they can be booked again
        cursor.execute("""
            DELETE FROM BOOKING_SEAT
            WHERE BookingID = %s
        """, (booking_id,))

        connection.commit()

    except Exception:

        connection.rollback()
        raise

    finally:

        cursor.close()
        connection.close()
