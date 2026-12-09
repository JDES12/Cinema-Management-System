
USE CinemaManagement;

START TRANSACTION;

INSERT INTO GENRES (GenreID, GenreName) VALUES
(1, 'Science Fiction'),
(2, 'Drama'),
(3, 'Adventure'),
(4, 'Mystery'),
(5, 'Animation'),
(6, 'Thriller');


INSERT INTO MOVIES (MovieID, Title, Duration_min, Rating, ReleaseDate) VALUES
(1, 'The Last Orbit',          128, 'PG-13', '2025-06-13'),
(2, 'Midnight in Harbor City', 112, '14A',   '2025-03-21'),
(3, 'The Enchanted Garden',     95, 'G',     '2025-07-04'),
(4, 'Code Red',                121, '14A',   '2025-09-12'),
(5, 'Beyond the Summit',       104, 'PG',    '2025-05-02');

INSERT INTO MOVIE_GENRE (MovieID, GenreID) VALUES
(1, 1), (1, 3),
(2, 2), (2, 4),
(3, 3), (3, 5),
(4, 1), (4, 6),
(5, 2), (5, 3);


INSERT INTO ACTORS (ActorID, FName, LName) VALUES
(1,  'Clara',   'Whitmore'),
(2,  'Javier',  'Ortega'),
(3,  'Hannah',  'Lindqvist'),
(4,  'Marcus',  'Bell'),
(5,  'Priya',   'Raman'),
(6,  'Tomas',   'Novak'),
(7,  'Grace',   'Okafor'),
(8,  'Owen',    'Fletcher'),
(9,  'Lucia',   'Moreno'),
(10, 'Kenji',   'Arai');


INSERT INTO MOVIE_CAST (MovieID, ActorID, RoleName) VALUES
(1, 1,  'Commander Elena Vance'),
(1, 10, 'Dr. Hiro Sato'),
(2, 4,  'Detective Sam Rourke'),
(2, 9,  'Isabel Cruz'),
(3, 3,  'Lily'),
(3, 8,  'Theo'),
(4, 5,  'Maya Iyer'),
(4, 2,  'Agent Luis Ferrer'),
(5, 6,  'Erik Holm'),
(5, 7,  'Ada Mensah'),
(5, 1,  'Rachel Stone');


INSERT INTO THEATERS (TheaterID, Name, City, Address) VALUES
(1, 'Harborview Cinemas Downtown', 'Vancouver', '850 Granville Street'),
(2, 'Harborview Cinemas Coquitlam', 'Coquitlam', '2929 Barnet Highway');


INSERT INTO SCREENS (ScreenID, TheaterID, ScreenNumber, Capacity) VALUES
(1, 1, 1, 10),
(2, 1, 2, 10),
(3, 2, 1, 10);

INSERT INTO SEATS (SeatID, ScreenID, RowLetter, SeatNumber) VALUES
(1, 1, 'A', 1), (2, 1, 'A', 2), (3, 1, 'A', 3), (4, 1, 'A', 4), (5, 1, 'A', 5),
(6, 1, 'B', 1), (7, 1, 'B', 2), (8, 1, 'B', 3), (9, 1, 'B', 4), (10, 1, 'B', 5),
(11, 2, 'A', 1), (12, 2, 'A', 2), (13, 2, 'A', 3), (14, 2, 'A', 4), (15, 2, 'A', 5),
(16, 2, 'B', 1), (17, 2, 'B', 2), (18, 2, 'B', 3), (19, 2, 'B', 4), (20, 2, 'B', 5),
(21, 3, 'A', 1), (22, 3, 'A', 2), (23, 3, 'A', 3), (24, 3, 'A', 4), (25, 3, 'A', 5),
(26, 3, 'B', 1), (27, 3, 'B', 2), (28, 3, 'B', 3), (29, 3, 'B', 4), (30, 3, 'B', 5);

INSERT INTO SHOWTIMES (ShowtimeID, MovieID, ScreenID, ShowDate, StartTime, Price) VALUES
(1, 1, 1, '2026-12-15', '13:00:00', 14.50),
(2, 2, 1, '2026-12-15', '17:00:00', 14.50),
(3, 3, 2, '2026-12-15', '12:30:00', 12.00),
(4, 4, 2, '2026-12-15', '16:00:00', 15.00),
(5, 5, 3, '2026-12-15', '14:00:00', 18.00),
(6, 1, 3, '2026-12-15', '18:00:00', 18.00),
(7, 3, 1, '2026-12-16', '13:00:00', 12.00),
(8, 4, 2, '2026-12-16', '19:00:00', 15.00),
(9, 2, 3, '2026-12-16', '15:30:00', 18.00);

INSERT INTO CUSTOMERS (CustomerID, FName, LName, Email, Phone) VALUES
(1,  'Daniel', 'Morris', 'daniel.morris@example.com', '604-555-0101'),
(2,  'Sofia',  'Chen',   'sofia.chen@example.com',    '604-555-0102'),
(3,  'Liam',   'Patel',  'liam.patel@example.com',    '604-555-0103'),
(4,  'Emma',   'Wilson', 'emma.wilson@example.com',   '604-555-0104'),
(5,  'Noah',   'Garcia', 'noah.garcia@example.com',   '604-555-0105'),
(6,  'Olivia', 'Kim',    'olivia.kim@example.com',    '604-555-0106'),
(7,  'Ethan',  'Brown',  'ethan.brown@example.com',   '604-555-0107'),
(8,  'Mia',    'Singh',  'mia.singh@example.com',     '604-555-0108'),
(9,  'Lucas',  'Taylor', 'lucas.taylor@example.com',  '604-555-0109'),
(10, 'Ava',    'Martin', 'ava.martin@example.com',    '604-555-0110');

INSERT INTO BOOKINGS (BookingID, CustomerID, BookingDate, Status) VALUES
(1,  1,  '2026-12-08 10:15:00', 'Paid'),
(2,  2,  '2026-12-08 10:30:00', 'Paid'),
(3,  3,  '2026-12-08 11:00:00', 'Paid'),
(4,  4,  '2026-12-08 11:20:00', 'Paid'),
(5,  5,  '2026-12-08 12:05:00', 'Paid'),
(6,  6,  '2026-12-08 12:30:00', 'Pending'),
(7,  7,  '2026-12-08 13:10:00', 'Paid'),
(8,  8,  '2026-12-08 13:45:00', 'Paid'),
(9,  9,  '2026-12-08 14:00:00', 'Paid'),
(10, 10, '2026-12-08 14:30:00', 'Paid');

INSERT INTO BOOKING_SEAT (BookingID, ShowtimeID, SeatID, TicketPrice) VALUES
(1,  1, 1,  14.50),
(1,  1, 2,  14.50),
(2,  1, 3,  14.50),
(2,  1, 4,  14.50),
(3,  2, 5,  14.50),
(4,  3, 11, 12.00),
(4,  3, 12, 12.00),
(5,  4, 13, 15.00),
(6,  5, 21, 18.00),
(7,  5, 22, 18.00),
(8,  6, 23, 18.00),
(8,  6, 24, 18.00),
(9,  7, 6,  12.00),
(10, 8, 14, 15.00),
(10, 8, 15, 15.00);

INSERT INTO PAYMENTS (PaymentID, BookingID, Amount, PaymentDate, PaymentMethod) VALUES
(1,  1,  29.00, '2026-12-08 10:16:00', 'Credit Card'),
(2,  2,  29.00, '2026-12-08 10:31:00', 'Debit Card'),
(3,  3,  14.50, '2026-12-08 11:01:00', 'Online'),
(4,  4,  24.00, '2026-12-08 11:21:00', 'Credit Card'),
(5,  5,  15.00, '2026-12-08 12:06:00', 'Cash'),
(6,  7,  18.00, '2026-12-08 13:11:00', 'Credit Card'),
(7,  8,  36.00, '2026-12-08 13:46:00', 'Debit Card'),
(8,  9,  12.00, '2026-12-08 14:01:00', 'Online'),
(9,  10, 30.00, '2026-12-08 14:31:00', 'Credit Card');

COMMIT;

SELECT 'GENRES' AS TableName, COUNT(*) AS RecordCount FROM GENRES
UNION ALL SELECT 'MOVIES',       COUNT(*) FROM MOVIES
UNION ALL SELECT 'MOVIE_GENRE',  COUNT(*) FROM MOVIE_GENRE
UNION ALL SELECT 'ACTORS',       COUNT(*) FROM ACTORS
UNION ALL SELECT 'MOVIE_CAST',   COUNT(*) FROM MOVIE_CAST
UNION ALL SELECT 'THEATERS',     COUNT(*) FROM THEATERS
UNION ALL SELECT 'SCREENS',      COUNT(*) FROM SCREENS
UNION ALL SELECT 'SEATS',        COUNT(*) FROM SEATS
UNION ALL SELECT 'SHOWTIMES',    COUNT(*) FROM SHOWTIMES
UNION ALL SELECT 'CUSTOMERS',    COUNT(*) FROM CUSTOMERS
UNION ALL SELECT 'BOOKINGS',     COUNT(*) FROM BOOKINGS
UNION ALL SELECT 'BOOKING_SEAT', COUNT(*) FROM BOOKING_SEAT
UNION ALL SELECT 'PAYMENTS',     COUNT(*) FROM PAYMENTS;
