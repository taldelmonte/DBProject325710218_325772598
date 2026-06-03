DROP PROCEDURE IF EXISTS public.pr_assign_agents_to_unassigned_bookings(INTEGER);

CREATE OR REPLACE PROCEDURE public.pr_assign_agents_to_unassigned_bookings(
    p_max_bookings_per_agent INTEGER DEFAULT 100000
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_booking_rec RECORD;
    v_agent_rec RECORD;

    v_total_agents INTEGER := 0;
    v_assigned_count INTEGER := 0;
    v_skipped_count INTEGER := 0;
BEGIN
    IF p_max_bookings_per_agent IS NULL OR p_max_bookings_per_agent <= 0 THEN
        RAISE EXCEPTION 'Maximum bookings per agent must be positive. Given: %',
            p_max_bookings_per_agent;
    END IF;

    SELECT COUNT(*)
    INTO v_total_agents
    FROM public.agents;

    IF v_total_agents = 0 THEN
        RAISE EXCEPTION 'Cannot assign agents because agents table is empty';
    END IF;

    FOR v_booking_rec IN
        SELECT
            bookingid,
            bookingdate,
            customerid,
            packageid,
            travelers_count
        FROM public.booking
        WHERE agent_id IS NULL
        ORDER BY bookingdate NULLS LAST, bookingid
    LOOP
        SELECT
            a.agent_id,
            CONCAT(a.first_name, ' ', a.last_name) AS agent_full_name,
            COUNT(b.bookingid) AS current_bookings_count
        INTO v_agent_rec
        FROM public.agents a
        LEFT JOIN public.booking b
            ON b.agent_id = a.agent_id
        GROUP BY a.agent_id, a.first_name, a.last_name
        ORDER BY COUNT(b.bookingid), a.agent_id
        LIMIT 1;

        IF v_agent_rec.current_bookings_count >= p_max_bookings_per_agent THEN
            v_skipped_count := v_skipped_count + 1;

        ELSE
            UPDATE public.booking
            SET agent_id = v_agent_rec.agent_id
            WHERE bookingid = v_booking_rec.bookingid;

            v_assigned_count := v_assigned_count + 1;
        END IF;
    END LOOP;

    INSERT INTO public.program_log (
        program_name,
        action_description,
        affected_rows
    )
    VALUES (
        'pr_assign_agents_to_unassigned_bookings',
        'Assigned agents to bookings without agents. Skipped: ' || v_skipped_count,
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
