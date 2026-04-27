--delete 1--
-- This query deletes bookings for flights whose destination country is France.
DELETE FROM booking b
USING flight f
JOIN destination d ON f.finaldestinationid = d.destinationid
WHERE b.flightid = f.flightid
  AND d.country = 'France';


--delete 2--
-- This query deletes pilots who have not operated any flights in the last 8 months.
DELETE FROM pilot p
WHERE NOT EXISTS (
    SELECT 1
    FROM operates o
         JOIN flight f ON o.flightid = f.flightid
    WHERE o.pilotid = p.pilotid
      AND f.departuredate >= CURRENT_DATE - INTERVAL '8 months'
);


--delete 2--
-- This query deletes customers who have not made any bookings in the last 10 years.
DELETE FROM customer c
WHERE NOT EXISTS (
    SELECT 1
    FROM booking b
    WHERE b.customerid = c.customerid
      AND b.bookingdate >= CURRENT_DATE - INTERVAL '10 years'
);