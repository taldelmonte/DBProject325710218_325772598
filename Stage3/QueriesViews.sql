--Creating Queries in our database--

SELECT 
    booking_id,
    customer_first_name,
    customer_last_name,
    package_name,
    package_price
FROM public.v_original_customer_packages
WHERE booking_status = 'Confirmed' AND package_price > 1500
ORDER BY package_price DESC;
-----------------------------------

SELECT 
    package_name,
    COUNT(booking_id) AS total_orders,
    SUM(package_price) AS total_revenue
FROM public.v_original_customer_packages
GROUP BY package_name
ORDER BY total_revenue DESC;

----------------------------------------------
--Creating the Queries in the database we received--

SELECT 
    payment_id,
    payment_amount,
    booking_id,
    customer_first_name,
    customer_last_name
FROM public.v_acquired_customer_payments
WHERE payment_status = 'Failed' AND payment_amount > 1000
ORDER BY payment_amount DESC;
--------------------------------------------------------


SELECT 
    payment_status,
    COUNT(payment_id) AS total_payments_count,
    SUM(payment_amount) AS total_revenue_accumulated
FROM public.v_acquired_customer_payments
GROUP BY payment_status
ORDER BY total_revenue_accumulated DESC;
