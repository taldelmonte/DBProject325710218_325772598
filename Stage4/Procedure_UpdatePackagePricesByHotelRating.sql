DROP PROCEDURE IF EXISTS public.pr_update_package_prices_by_hotel_rating(NUMERIC, NUMERIC, INTEGER);

CREATE OR REPLACE PROCEDURE public.pr_update_package_prices_by_hotel_rating(
    p_increase_percent NUMERIC DEFAULT 15,
    p_discount_percent NUMERIC DEFAULT 10,
    p_limit INTEGER DEFAULT 10
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_package_rec RECORD;

    v_limit INTEGER;
    v_old_price NUMERIC(12,2);
    v_new_price NUMERIC(12,2);
    v_reason TEXT;

    v_updated_count INTEGER := 0;
    v_skipped_count INTEGER := 0;
    v_rows_updated INTEGER := 0;
BEGIN
    IF p_increase_percent IS NULL OR p_increase_percent < 0 OR p_increase_percent > 100 THEN
        RAISE EXCEPTION 'Increase percent must be between 0 and 100. Given: %', p_increase_percent;
    END IF;

    IF p_discount_percent IS NULL OR p_discount_percent < 0 OR p_discount_percent >= 100 THEN
        RAISE EXCEPTION 'Discount percent must be between 0 and 99. Given: %', p_discount_percent;
    END IF;

    IF p_limit IS NULL OR p_limit <= 0 THEN
        RAISE EXCEPTION 'Limit must be positive. Given: %', p_limit;
    END IF;

    v_limit := LEAST(p_limit, 10);

    FOR v_package_rec IN
        SELECT
            tp.packageid,
            tp.packagename,
            tp.price AS package_price,
            h.hotel_id,
            h.hotel_name,
            h.rating
        FROM public.travelpackage tp
        JOIN public.hotels h
            ON tp.hotel_id = h.hotel_id
        WHERE h.rating IS NOT NULL
          AND (
                h.rating > 4.5
                OR h.rating < 3.0
              )
        ORDER BY tp.packageid
        LIMIT v_limit
    LOOP
        BEGIN
            v_old_price := v_package_rec.package_price;

            IF v_old_price IS NULL OR v_old_price <= 0 THEN
                RAISE EXCEPTION 'Package % has invalid price: %',
                    v_package_rec.packageid,
                    v_old_price;
            END IF;

            IF v_package_rec.rating > 4.5 THEN
                v_new_price := ROUND(v_old_price * (1 + p_increase_percent / 100), 2);

                v_reason :=
                    'High hotel rating ' || v_package_rec.rating ||
                    ' - package price increased by ' || p_increase_percent || '%';

            ELSIF v_package_rec.rating < 3.0 THEN
                v_new_price := ROUND(v_old_price * (1 - p_discount_percent / 100), 2);

                v_reason :=
                    'Low hotel rating ' || v_package_rec.rating ||
                    ' - package price discounted by ' || p_discount_percent || '%';
            END IF;

            UPDATE public.travelpackage
            SET price = v_new_price
            WHERE packageid = v_package_rec.packageid;

            GET DIAGNOSTICS v_rows_updated = ROW_COUNT;

            INSERT INTO public.program_log (
                program_name,
                action_description,
                affected_rows
            )
            VALUES (
                'pr_update_package_prices_by_hotel_rating',
                'UPDATED package_id=' || v_package_rec.packageid ||
                ', package_name=' || COALESCE(v_package_rec.packagename, 'Unknown') ||
                ', hotel=' || COALESCE(v_package_rec.hotel_name, 'Unknown') ||
                ', rating=' || v_package_rec.rating ||
                ', old_price=' || v_old_price ||
                ', new_price=' || v_new_price ||
                ', reason=' || v_reason,
                v_rows_updated
            );

            v_updated_count := v_updated_count + 1;

        EXCEPTION
            WHEN OTHERS THEN
                v_skipped_count := v_skipped_count + 1;

                INSERT INTO public.program_log (
                    program_name,
                    action_description,
                    affected_rows
                )
                VALUES (
                    'pr_update_package_prices_by_hotel_rating',
                    'SKIPPED package_id=' || COALESCE(v_package_rec.packageid::TEXT, 'Unknown') ||
                    ', reason=' || SQLERRM,
                    0
                );
        END;

        COMMIT;
    END LOOP;

    INSERT INTO public.program_log (
        program_name,
        action_description,
        affected_rows
    )
    VALUES (
        'pr_update_package_prices_by_hotel_rating',
        'FINISHED. Updated packages: ' || v_updated_count ||
        ', skipped packages: ' || v_skipped_count ||
        ', limit was: ' || v_limit,
        v_updated_count
    );

    COMMIT;
END;
$$;

------------------ הרצת פרוצדורה

CALL public.pr_update_package_prices_by_hotel_rating();

------------------- בדיקת פרוצדורה
--לפני הרצה
SELECT
    tp.packageid,
    tp.packagename,
    tp.price,
    h.hotel_id,
    h.hotel_name,
    h.rating
FROM public.travelpackage tp
JOIN public.hotels h
    ON tp.hotel_id = h.hotel_id
WHERE h.rating > 4.5
   OR h.rating < 3.0
ORDER BY tp.packageid
LIMIT 20;

-- אחרי הרצה
SELECT
    tp.packageid,
    tp.packagename,
    tp.price,
    h.hotel_id,
    h.hotel_name,
    h.rating
FROM public.travelpackage tp
JOIN public.hotels h
    ON tp.hotel_id = h.hotel_id
WHERE h.rating > 4.5
   OR h.rating < 3.0
ORDER BY tp.packageid
LIMIT 20;
