USE CinemaManagement;

SELECT   PaymentMethod,
         COUNT(*) AS TotalPayments,
         SUM(Amount) AS Revenue
FROM     PAYMENTS
GROUP BY PaymentMethod
ORDER BY Revenue DESC;

SELECT   M.Title AS Movie,
         COUNT(*) AS TicketsReserved
FROM     MOVIES AS M
         JOIN SHOWTIMES    AS ST ON M.MovieID     = ST.MovieID
         JOIN BOOKING_SEAT AS BS ON ST.ShowtimeID = BS.ShowtimeID
         JOIN BOOKINGS     AS B  ON BS.BookingID  = B.BookingID
WHERE    B.Status <> 'Cancelled'
GROUP BY M.Title
ORDER BY TicketsReserved DESC;

SELECT   B.BookingID, C.FName, C.LName,
         M.Title AS Movie,
         B.BookingDate,
         COUNT(BS.SeatID) AS Tickets,
         SUM(BS.TicketPrice) AS Total,
         B.Status
FROM     BOOKINGS AS B
         JOIN CUSTOMERS         AS C  ON B.CustomerID  = C.CustomerID
         LEFT JOIN BOOKING_SEAT AS BS ON B.BookingID   = BS.BookingID
         LEFT JOIN SHOWTIMES    AS ST ON BS.ShowtimeID = ST.ShowtimeID
         LEFT JOIN MOVIES       AS M  ON ST.MovieID    = M.MovieID
GROUP BY B.BookingID, C.FName, C.LName, M.Title, B.BookingDate, B.Status
ORDER BY B.BookingID DESC;

SELECT   ST.ShowtimeID, M.Title AS Movie,
         T.Name AS Theater, SC.ScreenNumber,
         ST.ShowDate, ST.StartTime,
         SC.Capacity,
         COUNT(BS.SeatID) AS ReservedSeats,
         ROUND(COUNT(BS.SeatID) * 100 / SC.Capacity, 1) AS OccupancyPct
FROM     SHOWTIMES AS ST
         JOIN MOVIES   AS M  ON ST.MovieID   = M.MovieID
         JOIN SCREENS  AS SC ON ST.ScreenID  = SC.ScreenID
         JOIN THEATERS AS T  ON SC.TheaterID = T.TheaterID
         LEFT JOIN BOOKING_SEAT AS BS ON ST.ShowtimeID = BS.ShowtimeID
GROUP BY ST.ShowtimeID, M.Title, T.Name, SC.ScreenNumber,
         ST.ShowDate, ST.StartTime, SC.Capacity
ORDER BY OccupancyPct DESC;

SELECT   ST.ShowtimeID, ST.ShowDate, ST.StartTime,
         M.Title AS Movie, M.Rating,
         T.Name AS Theater, SC.ScreenNumber AS Screen,
         ST.Price
FROM     SHOWTIMES AS ST
         JOIN MOVIES   AS M  ON ST.MovieID   = M.MovieID
         JOIN SCREENS  AS SC ON ST.ScreenID  = SC.ScreenID
         JOIN THEATERS AS T  ON SC.TheaterID = T.TheaterID
ORDER BY ST.ShowDate, ST.StartTime;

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
