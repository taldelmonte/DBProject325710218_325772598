-- =========================================
-- Select Queries
-- =========================================

-------------------------------------------------
-- Query 1: VIP Customers Report
-------------------------------------------------

SELECT DISTINCT c.firstname, c.lastname, c.email
FROM customer c
         JOIN booking b ON c.customerid = b.customerid
         JOIN flight f ON b.flightid = f.flightid
         JOIN destination d ON f.finaldestinationid = d.destinationid
WHERE d.city = 'London'
  AND EXTRACT(YEAR FROM f.arrivaldate) = 2027;

-------------------------------------------------

SELECT firstname, lastname, email
FROM customer
WHERE customerid IN (
    SELECT customerid
    FROM booking
    WHERE flightid IN (
        SELECT flightid
        FROM flight
        WHERE EXTRACT(YEAR FROM arrivaldate) = 2027
          AND finaldestinationid IN (
            SELECT destinationid
            FROM destination
            WHERE city = 'London'
        )
    )
);

-------------------------------------------------
-- Query 2: Experienced Pilots on Boeing Aircraft
-------------------------------------------------

SELECT DISTINCT p.fullname, p.experienceyears
FROM pilot p
         JOIN operates o ON p.pilotid = o.pilotid
         JOIN flight f ON o.flightid = f.flightid
         JOIN aircraft a ON f.aircraftid = a.aircraftid
WHERE p.status = 'Active'
  AND p.experienceyears > 10
  AND a.aircrafttype = 'Boeing'
ORDER BY p.experienceyears DESC;

-------------------------------------------------

SELECT p.fullname, p.experienceyears
FROM pilot p
WHERE p.status = 'Active'
  AND p.experienceyears > 10
  AND EXISTS (
    SELECT 1
    FROM operates o
             JOIN flight f ON o.flightid = f.flightid
             JOIN aircraft a ON f.aircraftid = a.aircraftid
    WHERE o.pilotid = p.pilotid AND a.aircrafttype = 'Boeing'
)
ORDER BY p.experienceyears DESC;

-------------------------------------------------
-- Query 3: Top 5 Most Profitable Travel Packages
-------------------------------------------------

SELECT tp.packagename, SUM(pay.amount) AS total_revenue
FROM travelpackage tp
         JOIN booking b ON tp.packageid = b.packageid
         JOIN payment pay ON b.paymentid = pay.paymentid
WHERE b.status != 'Cancelled'
GROUP BY tp.packageid, tp.packagename
ORDER BY total_revenue DESC
    LIMIT 5;

---------------------------------------------------

SELECT tp.packagename,
       (SELECT SUM(pay.amount)
        FROM booking b
                 JOIN payment pay ON b.paymentid = pay.paymentid
        WHERE b.packageid = tp.packageid AND b.status != 'Cancelled') AS total_revenue
FROM travelpackage tp
WHERE (SELECT SUM(pay.amount)
    FROM booking b
    JOIN payment pay ON b.paymentid = pay.paymentid
    WHERE b.packageid = tp.packageid AND b.status != 'Cancelled') IS NOT NULL
ORDER BY total_revenue DESC
    LIMIT 5;

-------------------------------------------------
-- Query 4: Low Occupancy Flights Alert (Profitability Risk)
-------------------------------------------------

SELECT f.flightid,
       org.city AS origin_city,
       dst.city AS destination_city,
       a.seatcount AS total_seats,
       COUNT(b.bookingid) AS confirmed_passengers
FROM flight f
         JOIN destination org ON f.origindestinationid = org.destinationid
         JOIN destination dst ON f.finaldestinationid = dst.destinationid
         JOIN aircraft a ON f.aircraftid = a.aircraftid
         JOIN booking b ON f.flightid = b.flightid
WHERE b.status = 'Confirmed'
GROUP BY f.flightid, org.city, dst.city, a.seatcount
HAVING COUNT(b.bookingid) < 20
ORDER BY confirmed_passengers ASC

-------------------------------------------------

SELECT f.flightid,
       (SELECT city FROM destination WHERE destinationid = f.origindestinationid) AS origin_city,
       (SELECT city FROM destination WHERE destinationid = f.finaldestinationid) AS destination_city,
       (SELECT seatcount FROM aircraft WHERE aircraftid = f.aircraftid) AS total_seats,
       (SELECT COUNT(*) FROM booking b WHERE b.flightid = f.flightid AND b.status = 'Confirmed') AS confirmed_passengers
FROM flight f
WHERE (SELECT COUNT(*) FROM booking b WHERE b.flightid = f.flightid AND b.status = 'Confirmed') < 20
ORDER BY confirmed_passengers ASC


-------------------------------------------------
-- Query 5: Best Value Packages (Long Duration & Low Cost)
-------------------------------------------------

SELECT packagename, startdate, enddate, price,
       (enddate - startdate) AS duration_days
FROM travelpackage
WHERE (enddate - startdate) > 7
  AND price < 1500
ORDER BY price ASC
    LIMIT 10;

-------------------------------------------------
-- Query 6: Pilot Workload Analysis
-------------------------------------------------

SELECT p.fullname, p.licensenumber, COUNT(o.flightid) AS assigned_flights
FROM pilot p
         JOIN operates o ON p.pilotid = o.pilotid
         JOIN flight f ON o.flightid = f.flightid
WHERE EXTRACT(MONTH FROM f.departuredate) = 11
GROUP BY p.pilotid, p.fullname, p.licensenumber
ORDER BY assigned_flights DESC

-------------------------------------------------
-- Query 7: Top 5 Most Profitable Countries
-------------------------------------------------

SELECT c.country, SUM(pay.amount) AS total_money_spent
FROM customer c
         JOIN booking b ON c.customerid = b.customerid
         JOIN payment pay ON b.paymentid = pay.paymentid
WHERE b.status = 'Confirmed'
GROUP BY c.country
ORDER BY total_money_spent DESC
    LIMIT 5;

-------------------------------------------------
-- Query 8: Customer Flight Search Engine (Smart Filter)
-------------------------------------------------

SELECT org.city AS origin_city,
       dst.city AS destination_city,
       f.departuredate,
       f.departuretime,
       ((f.arrivaldate + f.arrivaltime) - (f.departuredate + f.departuretime)) AS flight_duration
FROM flight f
         JOIN destination org ON f.origindestinationid = org.destinationid
         JOIN destination dst ON f.finaldestinationid = dst.destinationid
WHERE dst.country = 'France'
  AND f.departuretime BETWEEN '06:00:00' AND '12:00:00'
  AND f.departuredate >= CURRENT_DATE
ORDER BY flight_duration ASC
