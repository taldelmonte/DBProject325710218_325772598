--Creating Queries in our database--

SELECT 
    booking__id AS booking_id,
    customer_first_name,
    customer_last_name,
    payment_method,
    payment_amount
FROM public.v_acquired_customer_payments
WHERE payment_method = 'Credit Card' AND payment_amount > 1500
ORDER BY payment_amount DESC;
-----------------------------------

SELECT 
    payment_method,
    COUNT(payment_id) AS total_payments_count,
    SUM(payment_amount) AS total_revenue_accumulated
FROM public.v_acquired_customer_payments
GROUP BY payment_method
ORDER BY total_revenue_accumulated DESC;

----------------------------------------------
--Creating the Queries in the database we received--

SELECT 
    booking_id,
    assigned_hotel,
    operating_airline,
    payment_amount
FROM public.v_acquired_financial_operations
WHERE payment_status = 'Failed' AND payment_amount > 1500
ORDER BY payment_amount DESC;
--------------------------------------------------------


SELECT 
    booking_id,
    assigned_hotel,
    operating_airline,
    payment_status,
    payment_amount
FROM public.v_acquired_financial_operations
ORDER BY payment_amount DESC
LIMIT 10;

---------------------------------------------------במשולב
SELECT 
    booking_id,
    customer_first_name,
    customer_last_name,
    payment_method,
    payment_amount
FROM public.v_original_customer_payments
WHERE payment_method = 'Credit Card' AND payment_amount > 1500
ORDER BY payment_amount DESC;

---------------------------------------------------------
SELECT 
    payment_method,
    COUNT(payment_id) AS total_payments_count,
    SUM(payment_amount) AS total_revenue_accumulated
FROM public.v_original_customer_payments
GROUP BY payment_method
ORDER BY total_revenue_accumulated DESC;

----------------------------------------------
SELECT 
    booking_id,
    assigned_hotel,
    operating_airline,
    payment_status, 
    payment_amount
FROM public.v_acquired_financial_operations
ORDER BY payment_amount DESC
LIMIT 10;

--------------------------------------
SELECT 
    booking_id,
    assigned_hotel,
    operating_airline,
    payment_amount
FROM public.v_acquired_financial_operations
WHERE payment_status = 'Failed' AND payment_amount > 1500
ORDER BY payment_amount DESC;