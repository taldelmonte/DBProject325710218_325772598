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

CREATE TABLE IF NOT EXISTS public.package_price_history (
    history_id SERIAL PRIMARY KEY,
    packageid INTEGER NOT NULL,
    old_price NUMERIC(12,2),
    new_price NUMERIC(12,2),
    hotel_cost NUMERIC(12,2),
    flight_cost NUMERIC(12,2),
    nights_count INTEGER,
    markup_percent NUMERIC(5,2),
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_package_price_history_package
        FOREIGN KEY (packageid)
        REFERENCES public.travelpackage(packageid)
);
