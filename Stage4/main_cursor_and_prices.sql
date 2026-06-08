DO $$
DECLARE
    v_main_cursor REFCURSOR;
    v_row RECORD;
    v_fetch_count INTEGER := 0;
    
    -- משתנים לבדיקת חבילה שהשתנתה
    v_test_package_id INTEGER;
    v_test_package_name VARCHAR(100);
    v_hotel_rating NUMERIC;
    v_price_before NUMERIC;
    v_price_after NUMERIC;
BEGIN
    RAISE NOTICE '============================================================';
    RAISE NOTICE '   STARTING MAIN PROGRAM 2: REF CURSOR & PRICE UPDATES      ';
    RAISE NOTICE '============================================================';

    -- 1. זימון הפונקציה שמחזירה את ה-Ref Cursor
    v_main_cursor := public.fn_high_value_bookings_cursor(1500, NULL);
    RAISE NOTICE 'Ref Cursor successfully opened. Fetching top 3 VIP bookings:';

    -- לולאת FETCH למשיכת הנתונים מה-Ref Cursor
    LOOP
        FETCH NEXT FROM v_main_cursor INTO v_row;
        EXIT WHEN NOT FOUND OR v_fetch_count >= 3;
        
        v_fetch_count := v_fetch_count + 1;
        RAISE NOTICE '   [%] Booking ID: %, Customer: %, Total Paid: % NIS (Status: %), Package: %', 
                     v_fetch_count, v_row.booking_id, v_row.customer_full_name, 
                     v_row.payment_amount, v_row.payment_status, v_row.package_name;
    END LOOP;
    
    CLOSE v_main_cursor;

    RAISE NOTICE '============================================================';
    RAISE NOTICE '   PROCEEDING TO COMPONENT 2: HOTEL-RATING PRICE UPDATES    ';
    RAISE NOTICE '============================================================';

    -- 2. איתור אוטומטי של חבילה "מעניינת" (עם דירוג מעל 4.5 או מתחת ל-3.0) כדי להציג שינוי מחיר
    SELECT tp.packageid, tp.packagename, h.rating, tp.price
    INTO v_test_package_id, v_test_package_name, v_hotel_rating, v_price_before
    FROM public.travelpackage tp
    JOIN public.hotels h ON tp.hotel_id = h.hotel_id
    WHERE h.rating > 4.5 OR h.rating < 3.0
    ORDER BY tp.packageid
    LIMIT 1;

    -- אם נמצאה חבילה כזו, נעקוב אחריה
    IF v_test_package_id IS NOT NULL THEN
        RAISE NOTICE 'Selected target for validation -> Package ID: % (%), Hotel Rating: %, Original Price: % NIS', 
                     v_test_package_id, v_test_package_name, v_hotel_rating, v_price_before;
    ELSE
        RAISE NOTICE 'No packages found with rating > 4.5 or < 3.0. Checking Package ID 1 instead.';
        v_test_package_id := 1;
        SELECT price INTO v_price_before FROM public.travelpackage WHERE packageid = v_test_package_id;
    END IF;

    -- 3. הרצת הפרוצדורה
    RAISE NOTICE 'Executing bulk price update procedure (15%% increase / 10%% discount)...';
    CALL public.pr_update_package_prices_by_hotel_rating(15, 10, 5);

    -- 4. בדיקת המחיר לאחר הרצת הפרוצדורה
    SELECT price INTO v_price_after FROM public.travelpackage WHERE packageid = v_test_package_id;

    -- 5. תנאי חכם המציג את הוכחת השינוי בהתאם לתוצאה
    IF v_price_before IS DISTINCT FROM v_price_after THEN
        RAISE NOTICE '>> SUCCESS: Package ID % (%) updated successfully! Price changed from % NIS to % NIS (Based on rating %).', 
                     v_test_package_id, v_test_package_name, v_price_before, v_price_after, v_hotel_rating;
    ELSE
        RAISE NOTICE '>> NOTICE: Package ID % price remained % NIS. (Hotel rating % did not trigger update).', 
                     v_test_package_id, v_price_before, v_hotel_rating;
    END IF;

    RAISE NOTICE '============================================================';
    RAISE NOTICE '   MAIN PROGRAM 2 COMPLETED SUCCESSFULLY                    ';
    RAISE NOTICE '============================================================';
END $$;
