-- ====================================================================
-- סקריפט אינטגרציה, עיצוב מבנה מחדש ושאילתות - בסיס הנתונים DBSKY
-- קובץ תיעוד וסיכום פקודות הפרויקט המאוחד
-- ====================================================================

-- ====================================================================
-- חלק 1: התאמת מבנה הטבלאות (DDL) והרחבת ישויות לקראת מיזוג
-- פקודות אלו מבוצעות ב-DBSKY
-- ====================================================================

BEGIN;

-- --------------------------------------------------------------------
-- 1. טבלת לקוחות (customer)
-- במערכת השנייה מנוהל שדה תאריך לידה המופיע ב-ERD המשולב הנדרש לייבוא.
-- אנו מוסיפים את השדה כעת כ-NULL כדי לא לחסום רשומות קיימות בטבלה.
-- בנוסף, אנו מרחיבים מראש את שדות הטלפון והדרכון ל-50 תווים כדי למנוע חסימות אורך (VARCHAR).
-- --------------------------------------------------------------------
ALTER TABLE public.customer
    ADD COLUMN birth_date DATE NULL,
    ALTER COLUMN phone TYPE VARCHAR(50),
    ALTER COLUMN passportnumber TYPE VARCHAR(50);

-- הסרת אילוץ הבדיקה המקורי של הטלפון (chk_cust_phone) על מנת לאפשר 
-- קליטת מספרי טלפון בפורמטים שונים המגיעים מהמערכת הממוזגת (כגון מקפים).
ALTER TABLE public.customer 
    DROP CONSTRAINT IF EXISTS chk_cust_phone;


-- --------------------------------------------------------------------
-- 2. טבלת הזמנות (booking)
-- אגף ב' מנהל נתוני כמות נוסעים/אורחים ומקשר כל רשומת הזמנה לסוכן מטפל.
-- אנו מרחיבים את הטבלה כדי לשמור על שלמות המידע המשותף לפי ה-ERD המאוחד.
-- --------------------------------------------------------------------
ALTER TABLE public.booking
    ADD COLUMN travelers_count INTEGER NULL,
    ADD COLUMN agent_id INTEGER NULL;

-- ביטול חובת התשלום (paymentid) בטבלת ההזמנות כדי לאפשר קליטת הזמנות 
-- ללא רישום תשלום במקור מהמערכת הישנה (מניעת חסם NOT NULL בשילוב נתוני עבר).
ALTER TABLE public.booking ALTER COLUMN paymentid DROP NOT NULL;


-- --------------------------------------------------------------------
-- 3. טבלת טיסות (flight)
-- אגף ב' מנהל שדות ייעודיים עבור חברת התעופה, תאריך חזרה ומחיר הטיסה ברמת הרשומה.
-- אנו מרחיבים את הישות הנוכחית על מנת לקלוט את השדות המורחבים הללו.
-- --------------------------------------------------------------------
ALTER TABLE public.flight
    ADD COLUMN airline VARCHAR(255) NULL,
    ADD COLUMN return_date DATE NULL,
    ADD COLUMN price NUMERIC NULL;


-- --------------------------------------------------------------------
-- 4. טבלת חבילות נופש (travelpackage)
-- בהתאם להחלטת ה-ERD המשותף, אומצה גישת המערכת השנייה המקשרת חבילת נופש
-- באופן ישיר למלון ספציפי ולטיסה מוגדרת מראש, לצד הצגת מחיר ייעודי לאדם.
-- --------------------------------------------------------------------
ALTER TABLE public.travelpackage
    ADD COLUMN price_per_person NUMERIC NULL,
    ADD COLUMN hotel_id INTEGER NULL,
    ADD COLUMN flight_id INTEGER NULL,
    ADD COLUMN packagename VARCHAR(255) NULL,
    ADD COLUMN price NUMERIC NULL,
    ADD COLUMN startdate DATE NULL,
    ADD COLUMN enddate DATE NULL;

-- הסרת חובת ה-NOT NULL מהתאריכים כדי שיוכלו לקבל ערכים ריקים במידת הצורך
ALTER TABLE public.travelpackage ALTER COLUMN startdate DROP NOT NULL;
ALTER TABLE public.travelpackage ALTER COLUMN enddate DROP NOT NULL;


-- --------------------------------------------------------------------
-- 5. טבלת תשלומים (payment)
-- הטמעת שדה סטטוס תשלום (כגון 'שולם' / 'נכשל') לתיעוד מקיף של תנועות כספיות.
-- הקשר הלוגי נשאר על פי ארכיטקטורת DBSKY (ההזמנה מקושרת ומצביעה על התשלום).
-- --------------------------------------------------------------------
ALTER TABLE public.payment
    ADD COLUMN payment_status VARCHAR(50) NULL;


-- --------------------------------------------------------------------
-- 6. יצירת טבלת סוכנים חדשה (agents)
-- ישות חדשה לחלוטין במערכת DBSKY המהווה טבלת אם עצמאית, הנדרשת לצורך 
-- קישור המפתחות הזרים מטבלת ההזמנות המורחבת.
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.agents (
    agent_id INTEGER PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(150),
    phone VARCHAR(50)
);


-- --------------------------------------------------------------------
-- 7. יצירת טבלת מלונות חדשה (hotels)
-- ישות ליבה חדשה לייצוג אגף המלונאות המיובא. הטבלה מוגדרת עם אילוץ 
-- מפתח זר (FK) המקשר אותה באופן ישיר ויציב לטבלת היעדים הקיימת (destination).
-- --------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.hotels (
    hotel_id INTEGER PRIMARY KEY,
    hotel_name VARCHAR(255) NOT NULL,
    rating NUMERIC NULL,
    price_per_night NUMERIC NOT NULL,
    destination_id INTEGER,
    CONSTRAINT fk_hotels_destination FOREIGN KEY (destination_id) REFERENCES public.destination(destinationid)
);

COMMIT;


-- ====================================================================
-- חלק 2: שלב הכנת הנתונים והסטת מפתחות ב-NEWDB (למניעת התנגשויות PK)
-- פקודות אלו הורצו על NEWDB בלבד לפני ביצוע שלב הזרמת הנתונים בפועל
-- ====================================================================

BEGIN;

-- א. עדכון טבלת היעדים המיובאת והשדות התלויים בה (הסבה של +30)
UPDATE public.destinations SET destination_id = destination_id + 30;
UPDATE public.flights SET destination_id = destination_id + 30;
UPDATE public.hotels SET destination_id = destination_id + 30;

-- ב. הסבת מפתחות בטבלת הלקוחות וההזמנות המקושרות אליהם (+500)
-- שימוש בטכניקת טווח ביטחון זמני (100,000) למניעת שגיאות חסימה של מפתחות כפולים בזמן העדכון
UPDATE public.customers SET customer_id = customer_id + 100000;
UPDATE public.customers SET customer_id = customer_id - 100000 + 500;
UPDATE public.bookings SET customer_id = customer_id + 500;

-- ג. הסבת מפתחות בטבלת הטיסות וחבילות הנופש המצביעות עליהן (+500)
UPDATE public.flights SET flight_id = flight_id + 100000;
UPDATE public.flights SET flight_id = flight_id - 100000 + 500;
UPDATE public.vacationpackages SET flight_id = flight_id + 500;

-- ד. הסבת מפתחות בטבלת חבילות הנופש וההזמנות שלהן (+500)
UPDATE public.vacationpackages SET package_id = package_id + 100000;
UPDATE public.vacationpackages SET package_id = package_id - 100000 + 500;
UPDATE public.bookings SET package_id = package_id + 500;

-- ה. הסבת מפתחות בטבלת ההזמנות והתשלומים התלויים בהן (+20,000)
UPDATE public.bookings SET booking_id = booking_id + 200000;
UPDATE public.bookings SET booking_id = booking_id - 200000 + 20000;
UPDATE public.payments SET booking_id = booking_id + 20000;

-- ו. עדכון מפתחות ראשיים בטבלת התשלומים המיובאת (+20,000)
UPDATE public.payments SET payment_id = payment_id + 200000;
UPDATE public.payments SET payment_id = payment_id - 200000 + 20000;

COMMIT;


-- ====================================================================
-- חלק 3: שלב הזרמת הנתונים והמיזוג המעשי (Data Migration)
-- הפקודות מבוצעות ב-DBSKY ועושות שימוש ברכיב dblink לשאיבת מידע מ-NEWDB
-- ====================================================================

-- א. הפעלת רכיב dblink בבסיס הנתונים המאמץ (DBSKY)
CREATE EXTENSION IF NOT EXISTS dblink;


-- ב. הזרמת נתונים לטבלת סוכנים (agents) - טבלת אם עצמאית חדשה
INSERT INTO public.agents (agent_id, first_name, last_name, email, phone)
SELECT agent_id, first_name, last_name, email, phone
FROM dblink('host=localhost dbname=NEWDB user=TalDelmonte password=T1605dahan', 
            'SELECT agent_id, first_name, last_name, email, phone FROM public.agents') 
     AS remote_data(agent_id INT, first_name VARCHAR, last_name VARCHAR, email VARCHAR, phone VARCHAR)
ON CONFLICT (agent_id) DO NOTHING;


-- ג. הזרמת נתונים לטבלת לקוחות (customer) - הוספת הרשומות המוסבות (+500)
INSERT INTO public.customer (customerid, firstname, lastname, phone, email, country, birth_date, passportnumber)
SELECT customer_id, first_name, last_name, phone, email, 'Unknown', birth_date, passport_number
FROM dblink('host=localhost dbname=NEWDB user=TalDelmonte password=T1605dahan', 
            'SELECT customer_id, first_name, last_name, phone, email, birth_date, passport_number FROM public.customers') 
     AS remote_data(customer_id INT, first_name VARCHAR, last_name VARCHAR, phone VARCHAR, email VARCHAR, birth_date DATE, passport_number VARCHAR)
ON CONFLICT (customerid) DO NOTHING;


-- ד. הזרמת נתונים לטבלת מלונות (hotels) - הזרקת המלונות המוסבות (+30 ליעדים)
INSERT INTO public.hotels (hotel_id, hotel_name, rating, price_per_night, destination_id)
SELECT hotel_id, hotel_name, rating, price_per_night, destination_id
FROM dblink('host=localhost dbname=NEWDB user=TalDelmonte password=T1605dahan', 
            'SELECT hotel_id, hotel_name, rating, price_per_night, destination_id FROM public.hotels') 
     AS remote_data(hotel_id INT, hotel_name VARCHAR, rating NUMERIC, price_per_night NUMERIC, destination_id INT)
ON CONFLICT (hotel_id) DO NOTHING;


-- ה. הזרמת נתונים לטבלת טיסות (flight) - עם מנגנון החלפת הסטרינג ל-ID וניקוי רווחים
INSERT INTO public.flight (
    flightid, departuredate, departuretime, arrivaldate, arrivaltime, 
    aircraftid, origindestinationid, finaldestinationid, airline, return_date, price
)
SELECT DISTINCT ON (f.flight_id)
    f.flight_id,                 
    f.departure_date,           
    NULL, NULL, NULL, NULL,     
    d.destinationid,              -- החלפת המילה במספר מזהה היעד (או NULL אם העיר לא קיימת במקומית)
    f.destination_id,             
    f.airline,                  
    f.return_date,              
    f.price                     
FROM dblink('host=localhost dbname=NEWDB user=TalDelmonte password=T1605dahan', 
            'SELECT flight_id, departure_date, origin, destination_id, airline, return_date, price FROM public.flights') 
     AS f(flight_id INT, departure_date DATE, origin VARCHAR, destination_id INT, airline VARCHAR, return_date DATE, price NUMERIC)
LEFT JOIN public.destination d 
    ON TRIM(BOTH '‘'' ' FROM f.origin) = TRIM(BOTH '‘'' ' FROM d.city)
ORDER BY f.flight_id, d.destinationid
ON CONFLICT (flightid) DO NOTHING;


-- ו. הזרמת נתונים לטבלת חבילות נופש (travelpackage) - מותאם למבנה השדות הסופי והשארת תאריכים כ-NULL
INSERT INTO public.travelpackage (packageid, packagename, startdate, enddate, price, hotel_id, flight_id)
SELECT 
    package_id,        
    package_name,      
    NULL,              
    NULL,              
    price_per_person,  
    hotel_id, 
    flight_id
FROM dblink('host=localhost dbname=NEWDB user=TalDelmonte password=T1605dahan', 
            'SELECT package_id, package_name, price_per_person, hotel_id, flight_id FROM public.vacationpackages') 
     AS remote_data(package_id INT, package_name VARCHAR, price_per_person NUMERIC, hotel_id INT, flight_id INT)
ON CONFLICT (packageid) DO NOTHING;


-- ז. הזרמת נתונים לטבלת תשלומים (payment) - שימוש בשם הטבלה האמיתי במקור (payments)
INSERT INTO public.payment (paymentid, amount, payment_status)
SELECT payment_id, amount, 'Paid'
FROM dblink('host=localhost dbname=NEWDB user=TalDelmonte password=T1605dahan', 
            'SELECT payment_id, amount FROM public.payments') 
     AS remote_data(payment_id INT, amount NUMERIC)
ON CONFLICT (paymentid) DO NOTHING;


-- ח. הזרמת נתונים לטבלת הזמנות (booking) - כולל נטרול טריגר המחירים ושליפת הטיסה המקומית מהחבילה
-- 1. ניטרול זמני של הטריגרים על טבלת ההזמנות כדי למנוע חסימת מחירים לאדם מול מחיר כולל
ALTER TABLE public.booking DISABLE TRIGGER ALL;

-- 2. ביצוע ההזרקה המשולבת
INSERT INTO public.booking (
    bookingid, bookingdate, status, flightid, customerid, packageid, paymentid, travelers_count, agent_id
)
SELECT 
    remote.booking_id,        
    remote.booking_date,      
    remote.status,            
    tp.flight_id,              -- פתרון חסם NOT NULL: שליפת הטיסה המשויכת מתוך טבלת החבילות המקומית
    remote.customer_id,       
    remote.package_id,        
    remote.payment_id,         -- מקבל NULL בצורה נקייה במידה ואין תשלום תואם במקור
    remote.travelers_count,   
    remote.agent_id           
FROM dblink('host=localhost dbname=NEWDB user=TalDelmonte password=T1605dahan', 
            'SELECT b.booking_id, b.booking_date, b.status, b.customer_id, b.package_id, p.payment_id, b.travelers_count, b.agent_id 
             FROM public.bookings b
             LEFT JOIN public.payments p ON b.booking_id = p.booking_id') 
     AS remote(booking_id INT, booking_date DATE, status VARCHAR, customer_id INT, package_id INT, payment_id INT, travelers_count INT, agent_id INT)
LEFT JOIN public.travelpackage tp 
     ON remote.package_id = tp.packageid
ON CONFLICT (bookingid) DO NOTHING;

-- 3. הפעלה מחדש של הטריגרים לשמירה על חוקי המערכת מכאן ואילך
ALTER TABLE public.booking ENABLE TRIGGER ALL;

--הזרמת נתונים לטבלת partof
BEGIN;

INSERT INTO public.partof (destinationid, packageid)
SELECT DISTINCT
    f.finaldestinationid,
    tp.packageid
FROM public.travelpackage tp
JOIN public.flight f 
ON tp.flight_id = f.flightid
WHERE tp.packageid > 500
  AND f.finaldestinationid IS NOT NULL
ON CONFLICT (destinationid, packageid) DO NOTHING
RETURNING *;

COMMIT;
