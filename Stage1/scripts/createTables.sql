-- יצירת טבלת לקוחות
CREATE TABLE IF NOT EXISTS CUSTOMER (
    CustomerID INT NOT NULL, 
    FirstName VARCHAR (50) NOT NULL, 
    LastName VARCHAR (50) NOT NULL,
    Phone VARCHAR (10) NOT NULL,
    Email VARCHAR (100) NOT NULL,
    Country VARCHAR (50) NOT NULL,
    PassportNumber VARCHAR (20) NOT NULL,
    PRIMARY KEY (CustomerID), 
    CONSTRAINT chk_cust_phone CHECK (LENGTH(Phone) = 10 AND REGEXP_LIKE(Phone, '^[0-9]+$')), 
    CONSTRAINT chk_cust_email CHECK (Email LIKE '%_@__%._%'),
    CONSTRAINT unq_cust_email UNIQUE (Email), 
    CONSTRAINT unq_cust_passport UNIQUE (PassportNumber)
);

-- יצירת טבלת כלי טיס
CREATE TABLE IF NOT EXISTS AIRCRAFT (
    AircraftID INT NOT NULL,
    SeatCount INT NOT NULL,
    AircraftType VARCHAR (50) NOT NULL,
    ManufactureYear INT NOT NULL, 
    Model VARCHAR (50) NOT NULL,
    PRIMARY KEY (AircraftID),
    CONSTRAINT chk_air_seats CHECK (SeatCount > 0), 
    CONSTRAINT chk_air_year CHECK (ManufactureYear >= 1950)
);

-- יצירת טבלת יעדים
CREATE TABLE IF NOT EXISTS DESTINATION (
    DestinationID INT NOT NULL, 
    Description VARCHAR (200), 
    City VARCHAR (50) NOT NULL, 
    Country VARCHAR (50) NOT NULL, 
    PRIMARY KEY (DestinationID)
);

-- יצירת טבלת טיסות
CREATE TABLE IF NOT EXISTS FLIGHT (
    FlightID INT NOT NULL,
    DepartureDate DATE NOT NULL, 
    DepartureTime TIME NOT NULL, 
    ArrivalDate DATE NOT NULL, 
    ArrivalTime TIME NOT NULL, 
    AircraftID INT NOT NULL,
    OriginDestinationID INT NOT NULL,
    FinalDestinationID INT NOT NULL,
    PRIMARY KEY (FlightID), 
    FOREIGN KEY (AircraftID) REFERENCES AIRCRAFT(AircraftID),
    FOREIGN KEY (OriginDestinationID) REFERENCES DESTINATION(DestinationID),
    FOREIGN KEY (FinalDestinationID) REFERENCES DESTINATION(DestinationID), 
    CONSTRAINT chk_flt_dates CHECK (
        ArrivalDate > DepartureDate OR
        (ArrivalDate = DepartureDate AND ArrivalTime > DepartureTime)
    )
);

-- יצירת טבלת חבילות נופש
CREATE TABLE IF NOT EXISTS TRAVELPACKAGE (
    PackageID INT NOT NULL, 
    PackageName VARCHAR (100) NOT NULL, 
    StartDate DATE NOT NULL, 
    EndDate DATE NOT NULL, 
    Price NUMERIC(10,2) NOT NULL,
    PRIMARY KEY (PackageID), 
    CONSTRAINT chk_price CHECK (Price >= 0),
    CONSTRAINT chk_pkg_dates CHECK (EndDate > StartDate)
);

-- יצירת טבלת תשלומים
CREATE TABLE IF NOT EXISTS PAYMENT (
    PaymentID INT NOT NULL, 
    Payment_method VARCHAR (50) NOT NULL, 
    Amount NUMERIC(10,2) NOT NULL, 
    PaymentDate DATE NOT NULL, 
    PRIMARY KEY (PaymentID),
    CONSTRAINT chk_payment_method CHECK (Payment_method IN ('Credit Card', 'PayPal', 'Cash'))
);

-- יצירת טבלת הזמנות
CREATE TABLE IF NOT EXISTS BOOKING (
    BookingID INT NOT NULL, 
    BookingDate DATE NOT NULL, 
    Status VARCHAR (20) NOT NULL,
    FlightID INT NOT NULL, 
    CustomerID INT NOT NULL, 
    PackageID INT, 
    PaymentID INT NOT NULL, 
    PRIMARY KEY (BookingID), 
    FOREIGN KEY (FlightID) REFERENCES FLIGHT(FlightID), 
    FOREIGN KEY (CustomerID) REFERENCES CUSTOMER(CustomerID), 
    FOREIGN KEY (PackageID) REFERENCES TRAVELPACKAGE(PackageID), 
    FOREIGN KEY (PaymentID) REFERENCES PAYMENT(PaymentID),
    CONSTRAINT chk_booking_status CHECK (Status IN ('Pending', 'Confirmed', 'Cancelled'))
);

-- יצירת טבלת טייסים
CREATE TABLE IF NOT EXISTS PILOT (
    PilotID INT NOT NULL, 
    FullName VARCHAR (50) NOT NULL, 
    Phone VARCHAR (10) NOT NULL,
    LicenseNumber VARCHAR (50) NOT NULL, 
    ExperienceYears INT NOT NULL, 
    Status VARCHAR (20) NOT NULL, 
    PRIMARY KEY (PilotID), 
    CONSTRAINT chk_pilot_phone CHECK (LENGTH(Phone) = 10 AND REGEXP_LIKE(Phone, '^[0-9]+$')),
    CONSTRAINT unq_pilot_license UNIQUE (LicenseNumber),
    CONSTRAINT chk_pilot_status CHECK (Status IN ('Active', 'Inactive', 'On Leave'))
);

-- יצירת טבלת קשר בין יעדים לחבילות (PARTOF)
CREATE TABLE IF NOT EXISTS PARTOF (
    DestinationID INT NOT NULL, 
    PackageID INT NOT NULL, 
    PRIMARY KEY (DestinationID, PackageID), 
    FOREIGN KEY (DestinationID) REFERENCES DESTINATION(DestinationID), 
    FOREIGN KEY (PackageID) REFERENCES TRAVELPACKAGE(PackageID)
);

-- יצירת טבלת קשר בין טייסים לטיסות (OPERATES)
CREATE TABLE IF NOT EXISTS OPERATES (
    PilotID INT NOT NULL, 
    FlightID INT NOT NULL, 
    PRIMARY KEY (PilotID, FlightID), 
    FOREIGN KEY (PilotID) REFERENCES PILOT(PilotID), 
    FOREIGN KEY (FlightID) REFERENCES FLIGHT(FlightID)
);