-- ==========================================
-- Stage B
-- Indexes File (Index.sql)
-- ==========================================

-- ---------------------------------------------------------
-- Index 1: Destination City
-- Description: Speeds up searches filtering destinations by city name.
-- ---------------------------------------------------------
CREATE INDEX idx_destination_city ON DESTINATION(City);


-- ---------------------------------------------------------
-- Index 2: Booking Status
-- Description: Optimizes queries that filter bookings by their current status.
-- ---------------------------------------------------------
CREATE INDEX idx_booking_status ON BOOKING(Status);


-- ---------------------------------------------------------
-- Index 3: Flight Departure Date
-- Description: Improves performance for queries searching for flights on or after a specific date.
-- ---------------------------------------------------------
CREATE INDEX idx_flight_departure_date ON FLIGHT(DepartureDate);