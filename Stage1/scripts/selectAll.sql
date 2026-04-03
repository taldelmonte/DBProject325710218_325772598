-- =========================================
-- Retrieve all data from all tables
-- =========================================
SELECT * FROM CUSTOMER;
SELECT * FROM AIRCRAFT;
SELECT * FROM DESTINATION;
SELECT * FROM FLIGHT;
SELECT * FROM TRAVELPACKAGE;
SELECT * FROM PAYMENT;
SELECT * FROM BOOKING;
SELECT * FROM PILOT;
SELECT * FROM PARTOF;
SELECT * FROM OPERATES;

-- =========================================
-- Count number of records in each table
-- =========================================
SELECT 'CUSTOMER' AS table_name, COUNT(*) FROM CUSTOMER;
SELECT 'AIRCRAFT' AS table_name, COUNT(*) FROM AIRCRAFT;
SELECT 'DESTINATION' AS table_name, COUNT(*) FROM DESTINATION;
SELECT 'FLIGHT' AS table_name, COUNT(*) FROM FLIGHT;
SELECT 'TRAVELPACKAGE' AS table_name, COUNT(*) FROM TRAVELPACKAGE;
SELECT 'PAYMENT' AS table_name, COUNT(*) FROM PAYMENT;
SELECT 'BOOKING' AS table_name, COUNT(*) FROM BOOKING;
SELECT 'PILOT' AS table_name, COUNT(*) FROM PILOT;
SELECT 'PARTOF' AS table_name, COUNT(*) FROM PARTOF;
SELECT 'OPERATES' AS table_name, COUNT(*) FROM OPERATES;