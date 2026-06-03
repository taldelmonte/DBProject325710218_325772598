CREATE TABLE IF NOT EXISTS public.program_log (
    log_id SERIAL PRIMARY KEY,
    program_name VARCHAR(100) NOT NULL,
    action_description TEXT NOT NULL,
    affected_rows INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS public.customer_summary_history (
    summary_id SERIAL PRIMARY KEY,
    customerid INTEGER NOT NULL,
    customer_full_name TEXT,
    total_bookings INTEGER,
    confirmed_bookings INTEGER,
    cancelled_bookings INTEGER,
    failed_payments INTEGER,
    total_payment_amount NUMERIC(12,2),
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_customer_summary_customer
        FOREIGN KEY (customerid)
        REFERENCES public.customer(customerid)
);

