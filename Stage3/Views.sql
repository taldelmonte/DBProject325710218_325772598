--Creating the view in our database--

CREATE OR REPLACE VIEW public.v_acquired_customer_payments AS
SELECT 
    p.paymentid AS payment_id,
    p.amount AS payment_amount,
    p.paymentdate AS payment_timestamp,
    p.payment_method AS payment_method, 
    b.bookingid AS booking__id,
    b.bookingdate AS booking_date,
    c.customerid AS customer_id,
    c.firstname AS customer_first_name,
    c.lastname AS customer_last_name
FROM public.payment p
INNER JOIN public.booking b ON p.paymentid = b.paymentid
INNER JOIN public.customer c ON b.customerid = c.customerid;

SELECT * FROM public.v_acquired_customer_payments LIMIT 10;



--Creating the view in the database we received--
CREATE OR REPLACE VIEW public.v_acquired_financial_operations AS
SELECT 
    p.payment_id AS payment_id,
    p.amount AS payment_amount,
    p.payment_date AS payment_timestamp,
    p.payment_status AS payment_status,
    b.booking_id AS booking_id,
    h.hotel_name AS assigned_hotel,
    h.price_per_night AS hotel_rate,
    f.airline AS operating_airline
FROM public.payments p 
INNER JOIN public.bookings b ON p.booking_id = b.booking_id
INNER JOIN public.vacationpackages tp ON b.package_id = tp.package_id 
INNER JOIN public.hotels h ON tp.hotel_id = h.hotel_id 
INNER JOIN public.flights f ON tp.flight_id = f.flight_id; 


SELECT * FROM public.v_acquired_financial_operations LIMIT 10;


--------------------------------------------------------------------------במשולב
CREATE OR REPLACE VIEW public.v_original_customer_payments AS
SELECT 
    p.paymentid AS payment_id,
    p.amount AS payment_amount,
    p.paymentdate AS payment_timestamp,
    p.payment_method AS payment_method, 
    b.bookingid AS booking_id,
    b.bookingdate AS booking_date,
    c.customerid AS customer_id,
    c.firstname AS customer_first_name,
    c.lastname AS customer_last_name
FROM public.payment p
INNER JOIN public.booking b ON p.paymentid = b.paymentid
INNER JOIN public.customer c ON b.customerid = c.customerid;

SELECT * FROM public.v_original_customer_payments LIMIT 10;

-----------------------------------------------------------------
DROP VIEW IF EXISTS public.v_acquired_financial_operations;


CREATE VIEW public.v_acquired_financial_operations AS
SELECT 
    p.paymentid AS payment_id,
    p.amount AS payment_amount,
    p.paymentdate AS payment_timestamp,
    p.payment_status AS payment_status, ך
    b.bookingid AS booking_id,
    b.bookingdate AS booking_date,
    h.hotel_name AS assigned_hotel,
    h.price_per_night AS hotel_rate,
    f.airline AS operating_airline
FROM public.payment p
LEFT JOIN public.booking b ON p.paymentid = b.paymentid
LEFT JOIN public.travelpackage tp ON b.packageid = tp.packageid
LEFT JOIN public.hotels h ON tp.hotel_id = h.hotel_id
LEFT JOIN public.flight f ON tp.flight_id = f.flightid;