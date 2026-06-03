DROP FUNCTION IF EXISTS public.fn_customer_booking_summary(INTEGER);

CREATE OR REPLACE FUNCTION public.fn_customer_booking_summary(
    p_customer_id INTEGER
)
RETURNS TABLE (
    customer_id INTEGER,
    customer_full_name TEXT,
    total_bookings INTEGER,
    confirmed_bookings INTEGER,
    cancelled_bookings INTEGER,
    failed_payments INTEGER,
    total_payment_amount NUMERIC
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_customer_exists INTEGER;
    v_customer_name TEXT;

    v_total_bookings INTEGER := 0;
    v_confirmed_bookings INTEGER := 0;
    v_cancelled_bookings INTEGER := 0;
    v_failed_payments INTEGER := 0;
    v_total_payment_amount NUMERIC(12,2) := 0;

    v_booking_rec RECORD;

    cur_bookings CURSOR (cur_customer_id INTEGER) FOR
        SELECT
            b.bookingid,
            b.status AS booking_status,
            b.paymentid,
            p.amount,
            p.payment_status
        FROM public.booking b
        LEFT JOIN public.payment p
            ON b.paymentid = p.paymentid
        WHERE b.customerid = cur_customer_id;
BEGIN
    SELECT COUNT(*),
           MAX(CONCAT(firstname, ' ', lastname))
    INTO v_customer_exists, v_customer_name
    FROM public.customer
    WHERE customerid = p_customer_id;

    IF v_customer_exists = 0 THEN
        RAISE EXCEPTION 'Customer with id % does not exist', p_customer_id;
    END IF;

    OPEN cur_bookings(p_customer_id);

    LOOP
        FETCH cur_bookings INTO v_booking_rec;
        EXIT WHEN NOT FOUND;

        v_total_bookings := v_total_bookings + 1;

        IF v_booking_rec.booking_status = 'Confirmed' THEN
            v_confirmed_bookings := v_confirmed_bookings + 1;
        ELSIF v_booking_rec.booking_status = 'Cancelled' THEN
            v_cancelled_bookings := v_cancelled_bookings + 1;
        END IF;

        IF COALESCE(v_booking_rec.payment_status, 'Unknown') = 'Failed' THEN
            v_failed_payments := v_failed_payments + 1;
        END IF;

        IF COALESCE(v_booking_rec.payment_status, 'Paid') = 'Paid' THEN
            v_total_payment_amount :=
                v_total_payment_amount + COALESCE(v_booking_rec.amount, 0);
        END IF;
    END LOOP;

    CLOSE cur_bookings;

    INSERT INTO public.customer_summary_history (
        customerid,
        customer_full_name,
        total_bookings,
        confirmed_bookings,
        cancelled_bookings,
        failed_payments,
        total_payment_amount
    )
    VALUES (
        p_customer_id,
        v_customer_name,
        v_total_bookings,
        v_confirmed_bookings,
        v_cancelled_bookings,
        v_failed_payments,
        v_total_payment_amount
    );

    INSERT INTO public.program_log (
        program_name,
        action_description,
        affected_rows
    )
    VALUES (
        'fn_customer_booking_summary',
        'Calculated booking and payment summary for customer ' || p_customer_id,
        v_total_bookings
    );

    RETURN QUERY
    SELECT
        p_customer_id,
        v_customer_name,
        v_total_bookings,
        v_confirmed_bookings,
        v_cancelled_bookings,
        v_failed_payments,
        v_total_payment_amount;

EXCEPTION
    WHEN OTHERS THEN
        INSERT INTO public.program_log (
            program_name,
            action_description,
            affected_rows
        )
        VALUES (
            'fn_customer_booking_summary',
            'ERROR: ' || SQLERRM,
            0
        );

        RAISE;
END;
$$;

--------------------------------- בדיקת פונקציה 1

SELECT *
FROM public.fn_customer_booking_summary(1);

SELECT *
FROM public.customer_summary_history
ORDER BY summary_id DESC
LIMIT 5;

SELECT *
FROM public.program_log
ORDER BY log_id DESC
LIMIT 5;

-- בדיקת חריגה
SELECT *
FROM public.fn_customer_booking_summary(-999);
