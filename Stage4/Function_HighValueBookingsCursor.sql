DROP FUNCTION IF EXISTS public.fn_high_value_bookings_cursor(NUMERIC, VARCHAR);

CREATE OR REPLACE FUNCTION public.fn_high_value_bookings_cursor(
    p_min_amount NUMERIC DEFAULT 1500,
    p_payment_status VARCHAR DEFAULT NULL
)
RETURNS REFCURSOR
LANGUAGE plpgsql
AS $$
DECLARE
    v_cursor REFCURSOR := 'high_value_bookings_cursor';

    v_row RECORD;
    v_count INTEGER := 0;
    v_total_amount NUMERIC(12,2) := 0;

    v_status_filter VARCHAR := NULLIF(TRIM(p_payment_status), '');
BEGIN
    IF p_min_amount IS NULL OR p_min_amount < 0 THEN
        RAISE EXCEPTION 'Minimum amount must be a positive number. Given: %', p_min_amount;
    END IF;

    FOR v_row IN
        SELECT
            b.bookingid,
            p.amount
        FROM public.booking b
        INNER JOIN public.payment p
            ON b.paymentid = p.paymentid
        WHERE p.amount >= p_min_amount
          AND (
                v_status_filter IS NULL
                OR COALESCE(p.payment_status, 'Unknown') = v_status_filter
              )
    LOOP
        v_count := v_count + 1;
        v_total_amount := v_total_amount + COALESCE(v_row.amount, 0);
    END LOOP;

    INSERT INTO public.program_log (
        program_name,
        action_description,
        affected_rows
    )
    VALUES (
        'fn_high_value_bookings_cursor',
        'Opened cursor for bookings above amount ' || p_min_amount ||
        COALESCE(' with payment status ' || v_status_filter, ''),
        v_count
    );

    OPEN v_cursor FOR
        SELECT
            b.bookingid AS booking_id,
            b.bookingdate AS booking_date,
            b.status AS booking_status,

            c.customerid AS customer_id,
            CONCAT(c.firstname, ' ', c.lastname) AS customer_full_name,

            p.paymentid AS payment_id,
            p.amount AS payment_amount,
            COALESCE(p.payment_status, 'Unknown') AS payment_status,

            tp.packageid AS package_id,
            tp.packagename AS package_name,
            tp.price AS package_price,

            h.hotel_name AS hotel_name,
            f.airline AS airline,

            a.agent_id AS agent_id,
            CONCAT(a.first_name, ' ', a.last_name) AS agent_full_name

        FROM public.booking b
        INNER JOIN public.customer c
            ON b.customerid = c.customerid
        INNER JOIN public.payment p
            ON b.paymentid = p.paymentid
        LEFT JOIN public.travelpackage tp
            ON b.packageid = tp.packageid
        LEFT JOIN public.hotels h
            ON tp.hotel_id = h.hotel_id
        LEFT JOIN public.flight f
            ON f.flightid = COALESCE(tp.flight_id, b.flightid)
        LEFT JOIN public.agents a
            ON b.agent_id = a.agent_id
        WHERE p.amount >= p_min_amount
          AND (
                v_status_filter IS NULL
                OR COALESCE(p.payment_status, 'Unknown') = v_status_filter
              )
        ORDER BY p.amount DESC;

    RETURN v_cursor;

EXCEPTION
    WHEN OTHERS THEN
        INSERT INTO public.program_log (
            program_name,
            action_description,
            affected_rows
        )
        VALUES (
            'fn_high_value_bookings_cursor',
            'ERROR: ' || SQLERRM,
            0
        );

        RAISE;
END;
$$;

------------------------ בדיקת פונקציה 2
-- שלב ראשון
ROLLBACK;

BEGIN;

SELECT public.fn_high_value_bookings_cursor(1500, NULL);

-- שלב שני

FETCH ALL FROM high_value_bookings_cursor;

-- שלב שלישי
COMMIT;
