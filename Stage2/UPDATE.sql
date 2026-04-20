--UPDATE 1 -Pilots inactivity --
-- This query sets pilots to 'Inactive' if they have not operated any flights in the last 6 months.
UPDATE pilot p
SET status = 'Inactive'
WHERE p.pilotid NOT IN (
    SELECT o.pilotid
    FROM operates o
         JOIN flight f ON o.flightid = f.flightid
    WHERE f.departuredate >= CURRENT_DATE - INTERVAL '6 months'
);


--UPDATE 2-Increase price for popular packages  --
-- This query increases the price of travel packages that have more than 5 confirmed bookings by 20%.UPDATE flight
UPDATE travelpackage tp
SET price = price * 1.2
WHERE tp.packageid IN (
    SELECT b.packageid
    FROM booking b
    WHERE b.status = 'Confirmed'
    GROUP BY b.packageid
    HAVING COUNT(*) > 5
);


-- UPDATE 3 - Payment Adjustment for Flights in September 2026
-- This query applies a 10% surcharge to payments for flights scheduled between September 1, 2026 and September 10, 2026.
UPDATE payment p
SET amount = amount * 1.10
WHERE p.paymentid IN (
    SELECT b.paymentid
    FROM booking b
         JOIN flight f ON b.flightid = f.flightid
    WHERE f.departuredate BETWEEN DATE '2026-09-01' AND DATE '2026-09-10'
);