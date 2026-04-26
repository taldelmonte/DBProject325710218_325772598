-- ==========================================
-- Stage B
-- Constraints File (Constraints.sql)
-- ==========================================

-- ---------------------------------------------------------
-- Constraint 1: Travel Package Price Validation
-- Description: Ensures that a travel package price cannot be a negative number.
-- ---------------------------------------------------------

-- 1. Adding the constraint to the table
ALTER TABLE travelpackage
    ADD CONSTRAINT chk_package_price CHECK (price >= 0);

-- 2. Query to trigger the error (Run this to take a screenshot for the report)
-- This INSERT will FAIL because the price is -100.
INSERT INTO travelpackage (packagename, startdate, enddate, price)
VALUES ('Error Package', '2026-06-01', '2026-06-10', -100);


-- ---------------------------------------------------------
-- Constraint 2: Pilot Experience Validation
-- Description: Ensures that a pilot's years of experience cannot be negative.
-- ---------------------------------------------------------

-- 1. Adding the constraint to the table
ALTER TABLE pilot
    ADD CONSTRAINT chk_experience_years CHECK (experienceyears >= 0);

-- 2. Query to trigger the error (Run this to take a screenshot for the report)
-- This INSERT will FAIL because the experience years value is -5.
INSERT INTO pilot (fullname, phone, licensenumber, experienceyears, status)
VALUES ('Test Pilot', '0501234567', 'ZZ-000', -5, 'Active');


-- ---------------------------------------------------------
-- Constraint 3: Aircraft Seat Count Validation
-- Description: Ensures that an aircraft must have at least 1 seat (greater than 0).
-- ---------------------------------------------------------

-- 1. Adding the constraint to the table
ALTER TABLE aircraft
    ADD CONSTRAINT chk_seat_count CHECK (seatcount > 0);

-- 2. Query to trigger the error (Run this to take a screenshot for the report)
-- This INSERT will FAIL because the seat count is 0.
INSERT INTO aircraft (aircrafttype, model, manufactureyear, seatcount)
VALUES ('Boeing', 'Test Model', 2026, 0);