
USE CinemaManagement;

SELECT   ST.ShowtimeID, ST.ShowDate, ST.StartTime,
         M.Title AS Movie, M.Rating,
         T.Name AS Theater, SC.ScreenNumber AS Screen,
         ST.Price
FROM     SHOWTIMES AS ST
         JOIN MOVIES   AS M  ON ST.MovieID   = M.MovieID
         JOIN SCREENS  AS SC ON ST.ScreenID  = SC.ScreenID
         JOIN THEATERS AS T  ON SC.TheaterID = T.TheaterID
ORDER BY ST.ShowDate, ST.StartTime;

SELECT   ST.ShowtimeID, ST.ShowDate, ST.StartTime,
         M.Title AS Movie, SC.Capacity,
         COUNT(BS.SeatID) AS SeatsSold,
         SC.Capacity - COUNT(BS.SeatID) AS SeatsAvailable
FROM     SHOWTIMES AS ST
         JOIN MOVIES  AS M  ON ST.MovieID  = M.MovieID
         JOIN SCREENS AS SC ON ST.ScreenID = SC.ScreenID
         LEFT JOIN BOOKING_SEAT AS BS ON ST.ShowtimeID = BS.ShowtimeID
GROUP BY ST.ShowtimeID, ST.ShowDate, ST.StartTime, M.Title, SC.Capacity
ORDER BY SeatsSold DESC;

SELECT   M.Title AS Movie,
         COUNT(*) AS TicketsSold,
         SUM(BS.TicketPrice) AS TicketRevenue
FROM     MOVIES AS M
         JOIN SHOWTIMES    AS ST ON M.MovieID     = ST.MovieID
         JOIN BOOKING_SEAT AS BS ON ST.ShowtimeID = BS.ShowtimeID
         JOIN BOOKINGS     AS B  ON BS.BookingID  = B.BookingID
WHERE    B.Status <> 'Cancelled'
GROUP BY M.Title
ORDER BY TicketRevenue DESC;


SELECT   C.CustomerID, C.FName, C.LName, C.Email,
         COUNT(DISTINCT B.BookingID) AS Bookings,
         COUNT(*) AS Tickets,
         SUM(BS.TicketPrice) AS TicketTotal
FROM     CUSTOMERS AS C
         JOIN BOOKINGS     AS B  ON C.CustomerID = B.CustomerID
         JOIN BOOKING_SEAT AS BS ON B.BookingID  = BS.BookingID
WHERE    B.Status <> 'Cancelled'
GROUP BY C.CustomerID, C.FName, C.LName, C.Email
ORDER BY TicketTotal DESC;


SELECT   B.BookingID, B.BookingDate, C.FName, C.LName, C.Email,
         COUNT(*) AS Tickets,
         SUM(BS.TicketPrice) AS AmountDue
FROM     BOOKINGS AS B
         JOIN CUSTOMERS    AS C  ON B.CustomerID = C.CustomerID
         JOIN BOOKING_SEAT AS BS ON B.BookingID  = BS.BookingID
WHERE    B.Status = 'Pending'
GROUP BY B.BookingID, B.BookingDate, C.FName, C.LName, C.Email
ORDER BY B.BookingDate;


SELECT   M.Title, M.Rating, M.Duration_min, G.GenreName
FROM     MOVIES AS M
         JOIN MOVIE_GENRE AS MG ON M.MovieID  = MG.MovieID
         JOIN GENRES      AS G  ON MG.GenreID = G.GenreID
ORDER BY M.Title, G.GenreName;


SELECT   M.Title, A.FName, A.LName, MC.RoleName
FROM     MOVIES AS M
         JOIN MOVIE_CAST AS MC ON M.MovieID  = MC.MovieID
         JOIN ACTORS     AS A  ON MC.ActorID = A.ActorID
ORDER BY M.Title, A.LName;

SELECT   PaymentMethod,
         COUNT(*) AS Payments,
         SUM(Amount) AS TotalAmount,
         ROUND(AVG(Amount), 2) AS AverageAmount
FROM     PAYMENTS
GROUP BY PaymentMethod
ORDER BY TotalAmount DESC;
