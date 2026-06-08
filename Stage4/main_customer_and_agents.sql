DO $$
DECLARE
    v_customer_ids INTEGER[] := ARRAY[1, 2, -999]; -- מזהי לקוחות לבדיקה (כולל אחד שלא קיים בשביל ה-Exception)
    v_cust_id INTEGER;
    v_summary_rec RECORD;
    v_unassigned_count INTEGER;
BEGIN
    RAISE NOTICE '============================================================';
    RAISE NOTICE '   STARTING MAIN PROGRAM 1: CUSTOMER SUMMARIES & AGENTS     ';
    RAISE NOTICE '============================================================';

    FOREACH v_cust_id IN ARRAY v_customer_ids LOOP
        BEGIN
            RAISE NOTICE '------------------------------------------------------------';
            RAISE NOTICE 'Processing Customer ID: %', v_cust_id;

            SELECT * INTO v_summary_rec 
            FROM public.fn_customer_booking_summary(v_cust_id);

            IF v_summary_rec.total_bookings > 0 THEN
                RAISE NOTICE '>> Customer Name: %', v_summary_rec.customer_full_name;
                RAISE NOTICE '   Total Bookings: %, Confirmed: %, Cancelled: %', 
                             v_summary_rec.total_bookings, v_summary_rec.confirmed_bookings, v_summary_rec.cancelled_bookings;
                RAISE NOTICE '   Total Revenue: % NIS, Failed Payments: %', 
                             v_summary_rec.total_payment_amount, v_summary_rec.failed_payments;
            ELSE
                RAISE NOTICE '>> Customer % exists but has no bookings history.', v_cust_id;
            END IF;

        EXCEPTION
            WHEN OTHERS THEN
                RAISE NOTICE '>> [EXPECTED EXCEPTION] Caught error for Customer ID %: %', v_cust_id, SQLERRM;
        END;
    END LOOP;

    RAISE NOTICE '============================================================';
    RAISE NOTICE '   PROCEEDING TO COMPONENT 2: AGENT AUTO-ASSIGNMENT         ';
    RAISE NOTICE '============================================================';

    SELECT COUNT(*) INTO v_unassigned_count FROM public.booking WHERE agent_id IS NULL;
    RAISE NOTICE 'Number of bookings without an agent before process: %', v_unassigned_count;

    IF v_unassigned_count > 0 THEN
        RAISE NOTICE 'Calling procedure to assign agents to bookings...';
        CALL public.pr_assign_agents_to_unassigned_bookings(5);
        
        SELECT COUNT(*) INTO v_unassigned_count FROM public.booking WHERE agent_id IS NULL;
        RAISE NOTICE 'Number of bookings without an agent after process: %', v_unassigned_count;
    ELSE
        RAISE NOTICE 'No unassigned bookings found. Skipping procedure call.';
    END IF;

    RAISE NOTICE '============================================================';
    RAISE NOTICE '   MAIN PROGRAM 1 COMPLETED SUCCESSFULLY                    ';
    RAISE NOTICE '============================================================';
END $$;
