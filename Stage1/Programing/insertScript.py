import psycopg2
from psycopg2.extras import execute_batch
from faker import Faker
import random
from datetime import datetime, timedelta
import csv

fake = Faker()

# פרטי ההתחברות שלך
conn_params = {
    "host": "127.0.0.1",
    "database": "DB_SKYBOUND",
    "user": "TalDelmonte",
    "password": "T1605dahan"
}

REAL_LOCATIONS = [
    ("Miami", "USA"), ("New York", "USA"), ("Paris", "France"), ("Rome", "Italy"),
    ("Tokyo", "Japan"), ("Dubai", "UAE"), ("Barcelona", "Spain"), ("London", "UK"),
    ("Berlin", "Germany"), ("Amsterdam", "Netherlands"), ("Sydney", "Australia"),
    ("Toronto", "Canada"), ("Bangkok", "Thailand"), ("Vienna", "Austria"),
    ("Lisbon", "Portugal"), ("Prague", "Czech Republic"), ("Athens", "Greece")
]

def populate_database_vfinal():
    conn = None
    try:
        conn = psycopg2.connect(**conn_params)
        cur = conn.cursor()
        print("Connected! Cleaning up and starting full population...")

        # --- שלב 0: ניקוי טבלאות כדי להתחיל נקי (לפי סדר תלויות) ---
        cur.execute("TRUNCATE TABLE BOOKING, PAYMENT, FLIGHT, OPERATES, PARTOF CASCADE;")

        # --- שלב 1: שליפת נתונים קיימים (חבילות, לקוחות, טייסים) ---
        cur.execute("SELECT PackageID, Price FROM TRAVELPACKAGE")
        package_data = {r[0]: float(r[1]) for r in cur.fetchall()}
        all_package_ids = list(package_data.keys())

        cur.execute("SELECT CustomerID FROM CUSTOMER")
        all_customers = [r[0] for r in cur.fetchall()]

        cur.execute("SELECT PilotID FROM PILOT")
        all_pilots = [r[0] for r in cur.fetchall()]

        # --- 2. AIRCRAFT (השלמה ל-500) ---
        print("Completing Aircrafts (21-500)...")
        aircraft_data = [(i, random.randint(100, 400), random.choice(['Boeing', 'Airbus']),
                          random.randint(1990, 2024), f"Model-{random.randint(100, 999)}")
                         for i in range(21, 501)]
        execute_batch(cur, "INSERT INTO AIRCRAFT VALUES (%s, %s, %s, %s, %s)", aircraft_data)
        all_aircraft_ids = list(range(1, 501))

        # --- 3. DESTINATION (השלמה ל-500) ---
        print("Completing Destinations (21-500)...")
        dest_inserts = []
        for i in range(21, 501):
            city, country = random.choice(REAL_LOCATIONS)
            dest_inserts.append((i, f"Flight to {city} beautiful airport", city, country))
        execute_batch(cur, "INSERT INTO DESTINATION VALUES (%s, %s, %s, %s)", dest_inserts)
        all_dest_ids = list(range(1, 501))

        # --- 4. FLIGHT (500 רשומות עם זמנים דינמיים) ---
        print("Generating 500 Flights with realistic durations...")
        flight_inserts = []
        for i in range(1, 501):
            departure_dt = fake.date_time_between(start_date='now', end_date='+1y')
            duration_hours = random.randint(2, 12)
            arrival_dt = departure_dt + timedelta(hours=duration_hours)

            flight_inserts.append((
                i, departure_dt.date(), departure_dt.time().strftime('%H:%M:%S'),
                arrival_dt.date(), arrival_dt.time().strftime('%H:%M:%S'),
                random.choice(all_aircraft_ids), random.choice(all_dest_ids), random.choice(all_dest_ids)
            ))
        execute_batch(cur, "INSERT INTO FLIGHT VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", flight_inserts)

        # --- 5. PAYMENT & BOOKING (20,000 רשומות) ---
        print("Generating 20,000 synced Bookings and Payments...")
        payments = []
        bookings = []
        for i in range(1, 20001):
            has_package = random.choice([True, False])
            pkg_id = random.choice(all_package_ids) if has_package and all_package_ids else None
            amount = package_data[pkg_id] if pkg_id else round(random.uniform(400, 1500), 2)

            payments.append((i, random.choice(['Credit Card', 'PayPal', 'Cash']), amount, fake.date_this_year()))
            bookings.append((i, fake.date_this_year(), random.choice(['Confirmed', 'Pending']),
                             random.randint(1, 500), random.choice(all_customers), pkg_id, i))

        execute_batch(cur, "INSERT INTO PAYMENT VALUES (%s, %s, %s, %s)", payments)
        execute_batch(cur, "INSERT INTO BOOKING VALUES (%s, %s, %s, %s, %s, %s, %s)", bookings)

        # --- 6. PARTOF (קישור יעד לחבילה) ---
        print("Populating PARTOF table...")
        partof_inserts = []
        seen_pairs = set()
        while len(partof_inserts) < 500:
            pair = (random.choice(all_dest_ids), random.choice(all_package_ids))
            if pair not in seen_pairs:
                seen_pairs.add(pair)
                partof_inserts.append(pair)
        execute_batch(cur, "INSERT INTO PARTOF VALUES (%s, %s)", partof_inserts)

        # --- 7. OPERATES (קישור טייס לטיסה) ---
        print("Populating OPERATES table...")
        operates_inserts = []
        seen_operates = set()
        while len(operates_inserts) < 500:
            pair = (random.choice(all_pilots), random.randint(1, 500))
            if pair not in seen_operates:
                seen_operates.add(pair)
                operates_inserts.append(pair)
        execute_batch(cur, "INSERT INTO OPERATES VALUES (%s, %s)", operates_inserts)

        conn.commit()
        print("\n--- ALL DATA INSERTED SUCCESSFULLY! ---")
        print(f"Summary: 500 Flights, 20,000 Bookings, 500 Operates, 500 PartOf links.")

        # --- ייצוא הפלט לקובצי SQL ו-CSV ---
        tables_data = {
            "AIRCRAFT": (aircraft_data, ["AircraftID","Capacity","Type","YearMade","Model"]),
            "DESTINATION": (dest_inserts, ["DestinationID","Description","City","Country"]),
            "FLIGHT": (flight_inserts, ["FlightID","DepartureDate","DepartureTime","ArrivalDate","ArrivalTime","AircraftID","FromDestinationID","ToDestinationID"]),
            "BOOKING": (bookings, ["BookingID","BookingDate","Status","FlightID","CustomerID","PackageID","PaymentID"]),
            "PAYMENT": (payments, ["PaymentID","PaymentType","Amount","PaymentDate"]),
            "PARTOF": (partof_inserts, ["DestinationID","PackageID"]),
            "OPERATES": (operates_inserts, ["PilotID","FlightID"])
        }

        # יצוא ל-SQL
        with open("insert_output.sql", "w") as f:
            for table, (rows, _) in tables_data.items():
                for r in rows:
                    f.write(f"INSERT INTO {table} VALUES {r};\n")

        # יצוא ל-CSV
        for table, (rows, headers) in tables_data.items():
            with open(f"{table.lower()}_output.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                writer.writerows(rows)

        print("\n--- CSV and SQL export completed! ---")

    except Exception as e:
        print(f"Error: {e}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    populate_database_vfinal()