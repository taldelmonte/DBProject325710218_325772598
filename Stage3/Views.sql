--Creating the view in the database we received--
CREATE OR REPLACE VIEW public.v_acquired_financial_operations AS
SELECT 
    p.paymentid AS payment_id,
    p.amount AS payment_amount,
    p.payment_date AS payment_timestamp,
    p.payment_status AS payment_status,
    b.bookingid AS booking_id,
    h.hotel_name AS assigned_hotel,
    h.price_per_night AS hotel_rate,
    f.airline AS operating_airline
FROM public.payment p
INNER JOIN public.booking b ON p.paymentid = b.paymentid
INNER JOIN public.travelpackage tp ON b.packageid = tp.packageid
INNER JOIN public.hotels h ON tp.hotel_id = h.hotel_id
INNER JOIN public.flight f ON tp.flight_id = f.flightid;

SELECT * FROM public.v_acquired_financial_operations LIMIT 10;


--------------------------------------------------------------------------
--Creating the view in our database--

--Creating the view in the database we received--
CREATE OR REPLACE VIEW public.v_acquired_customer_payments AS
SELECT 
    p.payment_id AS payment_id,
    p.amount AS payment_amount,
    p.payment_date AS payment_timestamp,
    p.payment_status AS payment_status,
    b.booking_id AS booking_id,
    b.booking_date AS booking_date,
    c.customer_id AS customer_id,
    c.first_name AS customer_first_name,
    c.last_name AS customer_last_name
FROM public.payments p
INNER JOIN public.bookings b ON p.booking_id = b.booking_id
INNER JOIN public.customers c ON b.customer_id = c.customer_id;

SELECT * FROM public.v_acquired_customer_payments LIMIT 10;