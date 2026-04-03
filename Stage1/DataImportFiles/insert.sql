-- =========================================
-- INSERT DATA INTO DESTINATION TABLE
-- =========================================
-- This section inserts sample destinations for travel packages.
-- Each destination includes:
-- DestinationID - Unique identifier for the destination
-- Description   - Short description of the destination
-- City          - City name
-- Country       - Country name

INSERT INTO DESTINATION (DestinationID, Description, City, Country) VALUES
(1, 'Beautiful beaches and resorts', 'Miami', 'USA'),
(2, 'Historic old town', 'Rome', 'Italy'),
(3, 'Ski resorts and mountains', 'Zermatt', 'Switzerland'),
(4, 'Cultural capital', 'Tokyo', 'Japan'),
(5, 'Famous for vineyards', 'Bordeaux', 'France'),
(6, 'Iconic skyline and river', 'New York', 'USA'),
(7, 'Desert adventures', 'Dubai', 'UAE'),
(8, 'Beaches and nightlife', 'Barcelona', 'Spain'),
(9, 'Ancient temples', 'Kyoto', 'Japan'),
(10, 'Great wildlife safaris', 'Nairobi', 'Kenya'),
(11, 'Romantic city', 'Paris', 'France'),
(12, 'Adventure sports', 'Queenstown', 'New Zealand'),
(13, 'Island paradise', 'Bali', 'Indonesia'),
(14, 'Historic castles', 'Edinburgh', 'UK'),
(15, 'Tropical forests', 'Rio de Janeiro', 'Brazil'),
(16, 'Modern city and towers', 'Singapore', 'Singapore'),
(17, 'Vibrant markets', 'Marrakech', 'Morocco'),
(18, 'Cultural heritage', 'Istanbul', 'Turkey'),
(19, 'Fjords and nature', 'Bergen', 'Norway'),
(20, 'Snowy adventures', 'Aspen', 'USA');

-- =========================================
-- INSERT DATA INTO AIRCRAFT TABLE
-- =========================================
-- This section inserts sample aircraft data used for flights.
-- Each aircraft includes:
-- AircraftID       - Unique identifier for the aircraft
-- SeatCount        - Total number of passenger seats
-- AircraftType     - Manufacturer and general aircraft type
-- ManufactureYear  - Year the aircraft was manufactured
-- Model            - Specific aircraft model

INSERT INTO AIRCRAFT (AircraftID, SeatCount, AircraftType, ManufactureYear, Model) VALUES
(1, 180, 'Boeing 737', 2015, '737-800'),
(2, 220, 'Airbus A320', 2017, 'A320neo'),
(3, 300, 'Boeing 777', 2014, '777-300ER'),
(4, 250, 'Airbus A330', 2016, 'A330-300'),
(5, 150, 'Embraer E190', 2018, 'E190'),
(6, 350, 'Boeing 787', 2019, '787-9 Dreamliner'),
(7, 200, 'Airbus A321', 2015, 'A321-200'),
(8, 400, 'Airbus A380', 2012, 'A380-800'),
(9, 100, 'Bombardier CRJ900', 2016, 'CRJ900'),
(10, 280, 'Boeing 767', 2013, '767-300ER'),
(11, 180, 'Boeing 737', 2014, '737-700'),
(12, 220, 'Airbus A320', 2015, 'A320-200'),
(13, 250, 'Airbus A321', 2017, 'A321neo'),
(14, 300, 'Boeing 777', 2016, '777-200ER'),
(15, 150, 'Embraer E175', 2018, 'E175'),
(16, 200, 'Airbus A220', 2019, 'A220-300'),
(17, 180, 'Boeing 737', 2013, '737-900'),
(18, 350, 'Boeing 787', 2020, '787-8 Dreamliner'),
(19, 400, 'Airbus A380', 2011, 'A380-800'),
(20, 280, 'Boeing 767', 2012, '767-200ER');
