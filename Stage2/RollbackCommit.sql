-- ==============================
-- ROLLBACK DEMONSTRATION
-- ==============================

BEGIN;

-- Update operation (temporary change)
UPDATE aircraft
SET seatcount = seatcount + 10
WHERE aircraftid = 4;

-- Check state after update
SELECT aircraftid, seatcount
FROM aircraft
WHERE aircraftid = 4;

-- Undo changes
ROLLBACK;

-- Final check (should return original value)
SELECT aircraftid, seatcount
FROM aircraft
WHERE aircraftid = 4;

-- ==============================
-- COMMIT DEMONSTRATION
-- ==============================

BEGIN;

-- Update operation (permanent change)
UPDATE pilot
SET experienceyears = experienceyears + 1
WHERE pilotid = 1;

-- Check state after update
SELECT pilotid, fullname, experienceyears
FROM pilot
WHERE pilotid = 1;

-- Save changes permanently
COMMIT;

-- Final check (changes remain)
SELECT pilotid, fullname, experienceyears
FROM pilot
WHERE pilotid = 1;