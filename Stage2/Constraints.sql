-- ==========================================
-- Stage B
-- Constraints File (Constraints.sql)
-- ==========================================

-- ---------------------------------------------------------
-- Constraint 1: Flight Route Validation
-- Description: Ensures that a flight's origin and destination are different. 
-- This prevents data entry errors where a flight starts and ends at the same city.
-- ---------------------------------------------------------

-- 1. Adding the constraint
ALTER TABLE FLIGHT 
ADD CONSTRAINT chk_flight_destinations CHECK (OriginDestinationID != FinalDestinationID);

-- 2. Failure Query (Run to trigger error for report)
-- This will FAIL because Origin and Destination IDs are both set to 1.
INSERT INTO FLIGHT (FlightID, DepartureDate, DepartureTime, ArrivalDate, ArrivalTime, AircraftID, OriginDestinationID, FinalDestinationID) 
VALUES (9999, '2026-01-01', '10:00:00', '2026-01-01', '12:00:00', 1, 1, 1);


-- ---------------------------------------------------------
-- Constraint 2: Payment Amount Minimum Value
-- Description: Ensures that any recorded payment must be greater than zero. 
-- While package prices are checked, the actual payment record needs its own validation.
-- ---------------------------------------------------------

-- 1. Adding the constraint
ALTER TABLE PAYMENT 
ADD CONSTRAINT chk_payment_amount CHECK (Amount > 0);

-- 2. Failure Query (Run to trigger error for report)
-- This will FAIL because the payment amount is 0.
INSERT INTO PAYMENT (PaymentID, Payment_method, Amount, PaymentDate) 
VALUES (9999, 'Credit Card', 0, '2026-01-01');


-- ---------------------------------------------------------
-- Constraint 3: Pilot Experience Non-Negative Check
-- Description: Ensures that the 'ExperienceYears' field for a pilot cannot 
-- contain a negative number.
-- ---------------------------------------------------------

-- 1. Adding the constraint
ALTER TABLE PILOT 
ADD CONSTRAINT chk_pilot_experience CHECK (ExperienceYears >= 0);

-- 2. Failure Query (Run to trigger error for report)
-- This will FAIL because ExperienceYears is -2.
INSERT INTO PILOT (PilotID, FullName, Phone, LicenseNumber, ExperienceYears, Status) 
VALUES (9999, 'Test Pilot', '0501234567', 'ZZ-999', -2, 'Active');
