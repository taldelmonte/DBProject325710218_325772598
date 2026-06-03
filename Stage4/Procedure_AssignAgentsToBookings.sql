DROP PROCEDURE IF EXISTS public.pr_assign_agents_to_unassigned_bookings(INTEGER);

CREATE OR REPLACE PROCEDURE public.pr_assign_agents_to_unassigned_bookings(
    p_limit INTEGER DEFAULT 10
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_booking_rec RECORD;
    v_agent_id INTEGER;
    v_assigned_count INTEGER := 0;
BEGIN
    IF p_limit IS NULL OR p_limit <= 0 THEN
        RAISE EXCEPTION 'Limit must be positive. Given: %', p_limit;
    END IF;

    SELECT agent_id
    INTO v_agent_id
    FROM public.agents
    ORDER BY agent_id
    LIMIT 1;

    IF v_agent_id IS NULL THEN
        RAISE EXCEPTION 'Cannot assign agents because agents table is empty';
    END IF;

    FOR v_booking_rec IN
        SELECT bookingid
        FROM public.booking
        WHERE agent_id IS NULL
        ORDER BY bookingid
        LIMIT p_limit
    LOOP
        UPDATE public.booking
        SET agent_id = v_agent_id
        WHERE bookingid = v_booking_rec.bookingid;

        v_assigned_count := v_assigned_count + 1;
    END LOOP;

    INSERT INTO public.program_log (
        program_name,
        action_description,
        affected_rows
    )
    VALUES (
        'pr_assign_agents_to_unassigned_bookings',
        'Assigned one agent to up to ' || p_limit || ' bookings without agent',
        v_assigned_count
    );

EXCEPTION
    WHEN OTHERS THEN
        INSERT INTO public.program_log (
            program_name,
            action_description,
            affected_rows
        )
        VALUES (
            'pr_assign_agents_to_unassigned_bookings',
            'ERROR: ' || SQLERRM,
            0
        );

        RAISE;
END;
$$;
-----------------------------  הרצת פרוצדורה
CALL public.pr_assign_agents_to_unassigned_bookings();

----------------------------- בדיקת פרוצדורה
SELECT bookingid, bookingdate, customerid, packageid, agent_id
FROM public.booking
ORDER BY bookingid
LIMIT 20;

SELECT *
FROM public.program_log
ORDER BY log_id DESC
LIMIT 5;
-- excepted output "pr_assign_agents_to_unassigned_bookings"
