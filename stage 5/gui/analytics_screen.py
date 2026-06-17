import customtkinter as ctk
from tkinter import ttk, messagebox
from database import get_db_connection


class AnalyticsScreen(ctk.CTkToplevel):
    QUERY_DEFS = [
        (
            "Customers Flying to London in 2027",
            """
            SELECT DISTINCT c.firstname, c.lastname, c.email
            FROM public.customer c
            JOIN public.booking b ON c.customerid = b.customerid
            JOIN public.flight f ON b.flightid = f.flightid
            JOIN public.destination d ON f.finaldestinationid = d.destinationid
            WHERE d.city = 'London'
              AND EXTRACT(YEAR FROM f.arrivaldate) = 2027
            ORDER BY c.lastname, c.firstname;
            """,
            None,
            "This query finds customers who booked flights that arrive in London during 2027. "
            "It helps the manager identify a focused customer group for follow-up or marketing."
        ),
        (
            "Experienced Active Boeing Pilots",
            """
            SELECT DISTINCT p.fullname, p.experienceyears
            FROM public.pilot p
            JOIN public.operates o ON p.pilotid = o.pilotid
            JOIN public.flight f ON o.flightid = f.flightid
            JOIN public.aircraft a ON f.aircraftid = a.aircraftid
            WHERE p.status = 'Active'
              AND p.experienceyears > 10
              AND a.aircrafttype = 'Boeing'
            ORDER BY p.experienceyears DESC;
            """,
            None,
            "This query shows active pilots with more than 10 years of experience who operate Boeing aircraft. "
            "It helps the manager check pilot expertise and flight assignment quality."
        ),
        (
            "Top Revenue Travel Packages",
            """
            SELECT tp.packagename AS package_name,
                   SUM(pay.amount) AS total_revenue
            FROM public.travelpackage tp
            JOIN public.booking b ON tp.packageid = b.packageid
            JOIN public.payment pay ON b.paymentid = pay.paymentid
            WHERE b.status != 'Cancelled'
            GROUP BY tp.packageid, tp.packagename
            ORDER BY total_revenue DESC
            LIMIT 5;
            """,
            None,
            "This query ranks travel packages by total revenue from non-cancelled bookings. "
            "It helps the manager see which packages are most profitable."
        ),
        (
            "Flights With Low Occupancy",
            """
            SELECT f.flightid,
                   org.city AS origin_city,
                   dst.city AS destination_city,
                   a.seatcount AS total_seats,
                   COUNT(b.bookingid) AS confirmed_passengers
            FROM public.flight f
            JOIN public.destination org ON f.origindestinationid = org.destinationid
            JOIN public.destination dst ON f.finaldestinationid = dst.destinationid
            JOIN public.aircraft a ON f.aircraftid = a.aircraftid
            JOIN public.booking b ON f.flightid = b.flightid
            WHERE b.status = 'Confirmed'
            GROUP BY f.flightid, org.city, dst.city, a.seatcount
            HAVING COUNT(b.bookingid) < 20
            ORDER BY confirmed_passengers ASC
            LIMIT 50;
            """,
            None,
            "This query finds flights with fewer than 20 confirmed bookings. "
            "It helps the manager identify flights that may need promotion, price changes or cancellation review."
        ),
        (
            "Best Value Travel Packages",
            """
            SELECT packagename,
                   startdate,
                   enddate,
                   price,
                   (enddate - startdate) AS duration_days
            FROM public.travelpackage
            WHERE (enddate - startdate) > 7
              AND price < 1500
            ORDER BY price ASC
            LIMIT 10;
            """,
            None,
            "This query finds long travel packages with a relatively low price. "
            "It helps the manager identify attractive deals for customers."
        ),
        (
            "Most Profitable Customer Countries",
            """
            SELECT c.country,
                   SUM(pay.amount) AS total_money_spent
            FROM public.customer c
            JOIN public.booking b ON c.customerid = b.customerid
            JOIN public.payment pay ON b.paymentid = pay.paymentid
            WHERE b.status = 'Confirmed'
            GROUP BY c.country
            ORDER BY total_money_spent DESC
            LIMIT 5;
            """,
            None,
            "This query shows which customer countries generated the highest confirmed booking revenue. "
            "It helps the manager understand the strongest markets."
        ),
    ]

    def __init__(self, parent):
        super().__init__(parent)

        self.title("SkyBound - Reports & Advanced Actions")
        self.geometry("1280x820")
        self.resizable(False, False)
        self.configure(fg_color="#F6F8FC")
        self.grab_set()

        self.build_ui()
        self.show_ready_screen()

    # ------------------------------------------------------------
    # UI
    # ------------------------------------------------------------

    def build_ui(self):
        self.build_header()

        body = ctk.CTkFrame(self, fg_color="#F6F8FC")
        body.pack(fill="both", expand=True, padx=22, pady=18)

        body.grid_columnconfigure(0, weight=0)
        body.grid_columnconfigure(1, weight=1)
        body.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkScrollableFrame(
            body,
            width=330,
            fg_color="#FFFFFF",
            corner_radius=20,
            border_width=1,
            border_color="#E2E8F0"
        )
        self.sidebar.grid(row=0, column=0, sticky="nsw", padx=(0, 18))

        self.content = ctk.CTkFrame(
            body,
            fg_color="#FFFFFF",
            corner_radius=20,
            border_width=1,
            border_color="#E2E8F0"
        )
        self.content.grid(row=0, column=1, sticky="nsew")

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(2, weight=1)
        self.content.grid_rowconfigure(4, weight=1)

        self.build_sidebar()
        self.build_content_area()

    def build_header(self):
        header = ctk.CTkFrame(
            self,
            height=72,
            fg_color="#FFFFFF",
            corner_radius=0
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        left = ctk.CTkFrame(header, fg_color="transparent")
        left.pack(side="left", padx=28, pady=14)

        ctk.CTkLabel(
            left,
            text="📊",
            width=42,
            height=42,
            fg_color="#5B3DF5",
            corner_radius=12,
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(side="left", padx=(0, 12))

        title_box = ctk.CTkFrame(left, fg_color="transparent")
        title_box.pack(side="left")

        ctk.CTkLabel(
            title_box,
            text="Reports, Functions & Procedures",
            font=ctk.CTkFont(size=23, weight="bold"),
            text_color="#231A5A"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_box,
            text="All project queries, functions and procedures in one clear dashboard",
            font=ctk.CTkFont(size=12),
            text_color="#64748B"
        ).pack(anchor="w")

        ctk.CTkButton(
            header,
            text="Close",
            width=100,
            height=34,
            fg_color="#EEF2FF",
            hover_color="#DDD6FE",
            text_color="#5B3DF5",
            font=ctk.CTkFont(size=12, weight="bold"),
            command=self.destroy
        ).pack(side="right", padx=28)

    def build_sidebar(self):
        ctk.CTkLabel(
            self.sidebar,
            text="Control Panel",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#231A5A"
        ).pack(anchor="w", padx=20, pady=(22, 4))

        ctk.CTkLabel(
            self.sidebar,
            text="Choose an action. Results and proof of changes will appear on the right.",
            font=ctk.CTkFont(size=12),
            text_color="#64748B",
            wraplength=285,
            justify="left"
        ).pack(anchor="w", padx=20, pady=(0, 18))

        self.section("Business Queries")

        for index, (title, query, params, explanation) in enumerate(self.QUERY_DEFS, start=1):
            self.action_button(
                f"{index}. {title}",
                lambda t=title, q=query, p=params, e=explanation: self.run_query(t, q, p, e)
            )

        month_card = self.input_card("7. Pilot Workload by Month")
        self.month_entry = self.entry(month_card, "Month number", "11")
        self.small_button(
            month_card,
            "Run Pilot Workload",
            self.query_pilot_workload
        )

        country_card = self.input_card("8. Morning Flight Search")
        self.country_entry = self.entry(country_card, "Destination country", "France")
        self.small_button(
            country_card,
            "Run Flight Search",
            self.query_smart_flight_search
        )

        self.section("Functions")

        customer_card = self.input_card("Customer Booking Summary Report")
        self.customer_id_entry = self.entry(customer_card, "Customer ID", "1")
        self.small_button(
            customer_card,
            "Run Customer Summary",
            self.run_customer_summary
        )

        high_card = self.input_card("High Value Booking Finder")
        self.min_amount_entry = self.entry(high_card, "Minimum amount", "1500")

        self.payment_status_combo = ctk.CTkComboBox(
            high_card,
            values=["All", "Paid", "Pending", "Failed"],
            height=34,
            corner_radius=9,
            fg_color="#FFFFFF",
            border_color="#CBD5E1",
            button_color="#5B3DF5",
            button_hover_color="#4C2FE8"
        )
        self.payment_status_combo.pack(fill="x", padx=12, pady=(4, 8))
        self.payment_status_combo.set("All")

        self.small_button(
            high_card,
            "Run High Value Search",
            self.run_high_value_cursor
        )

        self.section("Procedures")

        assign_card = self.input_card("Auto-Assign Agents to Waiting Bookings")
        self.assign_limit_entry = self.entry(assign_card, "How many bookings", "5")
        self.small_button(
            assign_card,
            "Run Agent Assignment",
            self.run_assign_agents
        )

        price_card = self.input_card("Update Package Prices by Hotel Rating")
        self.increase_entry = self.entry(price_card, "Increase %", "15")
        self.discount_entry = self.entry(price_card, "Discount %", "10")
        self.price_limit_entry = self.entry(price_card, "Limit packages", "5")
        self.small_button(
            price_card,
            "Run Price Update",
            self.run_price_update
        )

        self.section("Custom Manager Query")

        custom_card = self.input_card("Write Your Own SELECT Query")

        ctk.CTkLabel(
            custom_card,
            text="Only SELECT queries are allowed. This is for filtering and viewing data, not for changing the database.",
            font=ctk.CTkFont(size=11),
            text_color="#64748B",
            wraplength=270,
            justify="left"
        ).pack(anchor="w", padx=12, pady=(0, 6))

        self.custom_query_textbox = ctk.CTkTextbox(
            custom_card,
            height=110,
            corner_radius=9,
            fg_color="#FFFFFF",
            border_color="#CBD5E1",
            border_width=1,
            font=ctk.CTkFont(size=11)
        )
        self.custom_query_textbox.pack(fill="x", padx=12, pady=(4, 8))

        self.custom_query_textbox.insert(
            "1.0",
            "SELECT *\nFROM public.booking\nWHERE status = 'Pending'\nLIMIT 20;"
        )

        self.small_button(
            custom_card,
            "Run Custom SELECT",
            self.run_custom_manager_query
        )

        self.section("Audit")

        self.action_button(
            "Show Program Log",
            self.show_program_log
        )

        self.action_button(
            "Show Customer Summary History",
            self.show_summary_history
        )

    def build_content_area(self):
        self.status_card = ctk.CTkFrame(
            self.content,
            height=88,
            fg_color="#F4F1FF",
            corner_radius=16
        )
        self.status_card.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=22,
            pady=(22, 14)
        )
        self.status_card.grid_propagate(False)

        self.status_icon = ctk.CTkLabel(
            self.status_card,
            text="✨",
            font=ctk.CTkFont(size=26)
        )
        self.status_icon.pack(side="left", padx=(18, 12))

        status_text = ctk.CTkFrame(
            self.status_card,
            fg_color="transparent"
        )
        status_text.pack(side="left", fill="both", expand=True, pady=12)

        self.status_title = ctk.CTkLabel(
            status_text,
            text="Ready",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#231A5A"
        )
        self.status_title.pack(anchor="w")

        self.status_msg = ctk.CTkLabel(
            status_text,
            text="Choose an action from the left.",
            font=ctk.CTkFont(size=12),
            text_color="#64748B",
            wraplength=820,
            justify="left"
        )
        self.status_msg.pack(anchor="w")

        self.main_title = ctk.CTkLabel(
            self.content,
            text="Main Result",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color="#231A5A"
        )
        self.main_title.grid(
            row=1,
            column=0,
            sticky="w",
            padx=22,
            pady=(0, 8)
        )

        self.main_table = ctk.CTkFrame(
            self.content,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )
        self.main_table.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=22,
            pady=(0, 16)
        )

        self.evidence_title = ctk.CTkLabel(
            self.content,
            text="Change Evidence / Audit Trail",
            font=ctk.CTkFont(size=17, weight="bold"),
            text_color="#231A5A"
        )
        self.evidence_title.grid(
            row=3,
            column=0,
            sticky="w",
            padx=22,
            pady=(0, 8)
        )

        self.evidence_table = ctk.CTkFrame(
            self.content,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )
        self.evidence_table.grid(
            row=4,
            column=0,
            sticky="nsew",
            padx=22,
            pady=(0, 22)
        )

    # ------------------------------------------------------------
    # SMALL UI HELPERS
    # ------------------------------------------------------------

    def section(self, text):
        ctk.CTkLabel(
            self.sidebar,
            text=text,
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#231A5A"
        ).pack(anchor="w", padx=20, pady=(18, 8))

    def action_button(self, text, command):
        ctk.CTkButton(
            self.sidebar,
            text=text,
            height=38,
            corner_radius=11,
            fg_color="#F4F1FF",
            hover_color="#DDD6FE",
            text_color="#4C1D95",
            font=ctk.CTkFont(size=12, weight="bold"),
            anchor="w",
            command=command
        ).pack(fill="x", padx=18, pady=4)

    def input_card(self, title):
        card = ctk.CTkFrame(
            self.sidebar,
            fg_color="#F8FAFC",
            corner_radius=14,
            border_width=1,
            border_color="#E2E8F0"
        )
        card.pack(fill="x", padx=18, pady=7)

        ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#334155",
            wraplength=270,
            justify="left"
        ).pack(anchor="w", padx=12, pady=(10, 4))

        return card

    def entry(self, parent, placeholder, default):
        entry = ctk.CTkEntry(
            parent,
            height=34,
            corner_radius=9,
            placeholder_text=placeholder,
            fg_color="#FFFFFF",
            border_color="#CBD5E1"
        )
        entry.pack(fill="x", padx=12, pady=(4, 6))
        entry.insert(0, str(default))
        return entry

    def small_button(self, parent, text, command):
        ctk.CTkButton(
            parent,
            text=text,
            height=34,
            corner_radius=9,
            fg_color="#5B3DF5",
            hover_color="#4C2FE8",
            font=ctk.CTkFont(size=12, weight="bold"),
            command=command
        ).pack(fill="x", padx=12, pady=(4, 12))

    # ------------------------------------------------------------
    # GENERAL HELPERS
    # ------------------------------------------------------------

    def set_status(self, title, message, mode="info"):
        styles = {
            "info": ("#F4F1FF", "#231A5A", "✨"),
            "success": ("#ECFDF5", "#065F46", "✅"),
            "warning": ("#FFF7ED", "#9A3412", "⚠️"),
            "error": ("#FEF2F2", "#991B1B", "❌"),
        }

        bg, title_color, icon = styles.get(mode, styles["info"])

        self.status_card.configure(fg_color=bg)
        self.status_icon.configure(text=icon)
        self.status_title.configure(text=title, text_color=title_color)
        self.status_msg.configure(text=message, text_color="#475569")

    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def show_main(self, title, columns, rows):
        self.main_title.configure(text=title)
        self.clear_frame(self.main_table)
        self.make_table(
            parent=self.main_table,
            columns=columns,
            rows=rows,
            empty_text="No rows found."
        )

    def show_evidence(self, title, columns, rows):
        self.evidence_title.configure(text=title)
        self.clear_frame(self.evidence_table)
        self.make_table(
            parent=self.evidence_table,
            columns=columns,
            rows=rows,
            empty_text="No evidence rows to display."
        )

    def make_table(self, parent, columns, rows, empty_text):
        if not rows:
            ctk.CTkLabel(
                parent,
                text=empty_text,
                font=ctk.CTkFont(size=13),
                text_color="#64748B"
            ).pack(expand=True, pady=30)
            return

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Analytics.Treeview",
            background="#FFFFFF",
            foreground="#1E293B",
            rowheight=32,
            fieldbackground="#FFFFFF",
            font=("Segoe UI", 10),
            borderwidth=0
        )

        style.configure(
            "Analytics.Treeview.Heading",
            background="#EEF2FF",
            foreground="#231A5A",
            font=("Segoe UI", 10, "bold"),
            rowheight=34,
            borderwidth=0
        )

        container = ctk.CTkFrame(parent, fg_color="#FFFFFF")
        container.pack(fill="both", expand=True, padx=6, pady=6)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        tree = ttk.Treeview(
            container,
            columns=columns,
            show="headings",
            style="Analytics.Treeview"
        )

        for col in columns:
            heading = str(col).replace("_", " ").title()
            tree.heading(col, text=heading, anchor="w")
            tree.column(
                col,
                width=max(120, min(260, len(heading) * 12 + 80)),
                anchor="w"
            )

        y_scroll = ttk.Scrollbar(
            container,
            orient="vertical",
            command=tree.yview
        )
        x_scroll = ttk.Scrollbar(
            container,
            orient="horizontal",
            command=tree.xview
        )

        tree.configure(
            yscrollcommand=y_scroll.set,
            xscrollcommand=x_scroll.set
        )

        tree.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")

        for index, row in enumerate(rows):
            clean_row = tuple(
                "None" if value is None else value
                for value in row
            )

            tag = "even" if index % 2 == 0 else "odd"

            tree.insert(
                "",
                "end",
                values=clean_row,
                tags=(tag,)
            )

        tree.tag_configure("even", background="#FFFFFF")
        tree.tag_configure("odd", background="#F8FAFC")

    def fetch(self, query, params=None):
        conn = get_db_connection()

        if not conn:
            return [], []

        try:
            cursor = conn.cursor()
            cursor.execute(query, params or ())

            rows = cursor.fetchall() if cursor.description else []
            columns = [
                desc[0]
                for desc in cursor.description
            ] if cursor.description else []

            cursor.close()
            conn.close()

            return columns, rows

        except Exception as e:
            conn.rollback()
            conn.close()
            raise e

    def get_int(self, entry, name, minimum=1, maximum=None):
        try:
            value = int(entry.get().strip())

        except ValueError:
            raise ValueError(f"{name} must be a whole number.")

        if value < minimum:
            raise ValueError(f"{name} must be at least {minimum}.")

        if maximum is not None and value > maximum:
            raise ValueError(f"{name} must be at most {maximum}.")

        return value

    def get_float(self, entry, name, minimum=0, maximum=None):
        try:
            value = float(entry.get().strip())

        except ValueError:
            raise ValueError(f"{name} must be a number.")

        if value < minimum:
            raise ValueError(f"{name} must be at least {minimum}.")

        if maximum is not None and value > maximum:
            raise ValueError(f"{name} must be at most {maximum}.")

        return value

    def latest_logs(self, program_name=None, limit=10):
        if program_name:
            return self.fetch("""
                SELECT
                    log_id,
                    program_name,
                    action_description,
                    affected_rows,
                    created_at
                FROM public.program_log
                WHERE program_name = %s
                ORDER BY log_id DESC
                LIMIT %s;
            """, (program_name, limit))

        return self.fetch("""
            SELECT
                log_id,
                program_name,
                action_description,
                affected_rows,
                created_at
            FROM public.program_log
            ORDER BY log_id DESC
            LIMIT %s;
        """, (limit,))

    def run_query(self, title, query, params=None, explanation=None):
        try:
            columns, rows = self.fetch(query, params)

            self.show_main(
                title=title,
                columns=tuple(columns),
                rows=rows
            )

            evidence_text = explanation if explanation else "This is a SELECT query. No database change was made."

            self.show_evidence(
                title="Query Explanation",
                columns=("explanation",),
                rows=[
                    (evidence_text,),
                    ("This query is read-only and does not change the database.",)
                ]
            )

            self.set_status(
                title="Query completed successfully",
                message=(
                    f"{title} finished successfully. "
                    f"{len(rows)} rows were found. "
                    f"{evidence_text}"
                ),
                mode="success"
            )

            messagebox.showinfo(
                "Query Completed",
                f"{title} completed successfully.\n\n"
                f"Rows found: {len(rows)}\n\n"
                f"What this query does:\n{evidence_text}"
            )

        except Exception as e:
            self.handle_error(f"{title} failed", e)

    def show_ready_screen(self):
        self.set_status(
            title="Ready to run actions",
            message=(
                "This screen includes all business queries, both functions, "
                "both procedures and a custom manager SELECT query area. "
                "Procedures show before/after evidence."
            ),
            mode="info"
        )

        self.show_main(
            title="Dashboard Overview",
            columns=("area", "what_it_runs", "proof_for_lecturer"),
            rows=[
                (
                    "Business Queries",
                    "8 SELECT queries",
                    "Result table + explanation"
                ),
                (
                    "Functions",
                    "Customer summary + high value booking finder",
                    "Returned rows + history/log rows"
                ),
                (
                    "Procedures",
                    "Assign agents + update prices",
                    "Before/after comparison"
                ),
                (
                    "Custom Manager Query",
                    "Manager can write a safe SELECT query",
                    "Read-only filtered result"
                ),
                (
                    "Audit",
                    "program_log + customer_summary_history",
                    "Proof of changes"
                ),
            ]
        )

        self.show_evidence(
            title="How to present this screen",
            columns=("step", "instruction"),
            rows=[
                (
                    "1",
                    "Run any query and show the result table and explanation."
                ),
                (
                    "2",
                    "Run a function and show the result plus the audit/history table."
                ),
                (
                    "3",
                    "Run procedures with a small limit, for example 5, and show before/after evidence."
                ),
                (
                    "4",
                    "Use the custom query area to demonstrate that the manager can filter data freely."
                ),
            ]
        )

    # ------------------------------------------------------------
    # SPECIAL QUERIES WITH INPUTS
    # ------------------------------------------------------------

    def query_pilot_workload(self):
        try:
            month = self.get_int(
                self.month_entry,
                "Month",
                1,
                12
            )

            self.run_query(
                title=f"Pilot Workload - Month {month}",
                query="""
                    SELECT
                        p.fullname AS pilot_name,
                        p.licensenumber AS license_number,
                        COUNT(o.flightid) AS assigned_flights
                    FROM public.pilot p
                    JOIN public.operates o ON p.pilotid = o.pilotid
                    JOIN public.flight f ON o.flightid = f.flightid
                    WHERE EXTRACT(MONTH FROM f.departuredate) = %s
                    GROUP BY p.pilotid, p.fullname, p.licensenumber
                    ORDER BY assigned_flights DESC;
                """,
                params=(month,),
                explanation=(
                    f"This query counts how many flights each pilot operates in month {month}. "
                    "It helps the manager see workload distribution between pilots."
                )
            )

        except Exception as e:
            self.handle_error(
                "Pilot Workload query failed",
                e
            )

    def query_smart_flight_search(self):
        try:
            country = self.country_entry.get().strip()

            if not country:
                raise ValueError("Destination country is required.")

            self.run_query(
                title=f"Morning Flights to {country}",
                query="""
                    SELECT
                        org.city AS origin_city,
                        dst.city AS destination_city,
                        f.departuredate,
                        f.departuretime,
                        (
                            (f.arrivaldate + f.arrivaltime)
                            -
                            (f.departuredate + f.departuretime)
                        ) AS flight_duration
                    FROM public.flight f
                    JOIN public.destination org
                        ON f.origindestinationid = org.destinationid
                    JOIN public.destination dst
                        ON f.finaldestinationid = dst.destinationid
                    WHERE dst.country = %s
                      AND f.departuretime BETWEEN '06:00:00' AND '12:00:00'
                      AND f.departuredate >= CURRENT_DATE
                    ORDER BY flight_duration ASC
                    LIMIT 50;
                """,
                params=(country,),
                explanation=(
                    f"This query searches for upcoming morning flights to {country}. "
                    "It is useful when a manager wants to quickly filter flights by destination and departure time."
                )
            )

        except Exception as e:
            self.handle_error(
                "Morning Flight Search query failed",
                e
            )

    # ------------------------------------------------------------
    # FUNCTIONS
    # ------------------------------------------------------------

    def run_customer_summary(self):
        try:
            customer_id = self.get_int(
                self.customer_id_entry,
                "Customer ID",
                1
            )

            columns, rows = self.fetch("""
                SELECT *
                FROM public.fn_customer_booking_summary(%s);
            """, (customer_id,))

            self.show_main(
                title="Customer Booking Summary Report",
                columns=tuple(columns),
                rows=rows
            )

            evidence_columns, evidence_rows = self.fetch("""
                SELECT
                    summary_id,
                    customerid,
                    customer_full_name,
                    total_bookings,
                    confirmed_bookings,
                    cancelled_bookings,
                    failed_payments,
                    total_payment_amount,
                    generated_at
                FROM public.customer_summary_history
                WHERE customerid = %s
                ORDER BY summary_id DESC
                LIMIT 5;
            """, (customer_id,))

            self.show_evidence(
                title="Evidence: customer_summary_history after function",
                columns=tuple(evidence_columns),
                rows=evidence_rows
            )

            self.set_status(
                title="Customer summary created successfully",
                message=(
                    f"The system calculated a full booking summary for customer {customer_id}: "
                    "total bookings, confirmed bookings, cancelled bookings, failed payments "
                    "and total payment amount. A new history row was added below as proof."
                ),
                mode="success"
            )

            messagebox.showinfo(
                "Customer Summary Created",
                f"Customer summary for customer {customer_id} was created successfully.\n\n"
                "What happened:\n"
                "- The function calculated total bookings.\n"
                "- It counted confirmed and cancelled bookings.\n"
                "- It checked failed payments.\n"
                "- It calculated the total payment amount.\n"
                "- It inserted a new row into customer_summary_history.\n\n"
                "The result appears in the main table and the proof appears in the evidence table."
            )

        except Exception as e:
            self.handle_error(
                "Customer Summary function failed",
                e
            )

    def run_high_value_cursor(self):
        conn = get_db_connection()

        if not conn:
            return

        try:
            min_amount = self.get_float(
                self.min_amount_entry,
                "Minimum amount",
                0
            )

            status = self.payment_status_combo.get()
            status_param = None if status == "All" else status

            cursor = conn.cursor()

            cursor.execute("BEGIN;")

            cursor.execute(
                "SELECT public.fn_high_value_bookings_cursor(%s, %s);",
                (min_amount, status_param)
            )

            cursor.execute(
                "FETCH ALL FROM high_value_bookings_cursor;"
            )

            rows = cursor.fetchall()
            columns = [
                desc[0]
                for desc in cursor.description
            ]

            cursor.execute("COMMIT;")

            cursor.close()
            conn.close()

            self.show_main(
                title="High Value Booking Finder",
                columns=tuple(columns),
                rows=rows
            )

            log_columns, log_rows = self.latest_logs(
                program_name="fn_high_value_bookings_cursor",
                limit=8
            )

            self.show_evidence(
                title="Evidence: program_log after high value booking search",
                columns=tuple(log_columns),
                rows=log_rows
            )

            self.set_status(
                title="High value bookings found successfully",
                message=(
                    f"The function searched for bookings with payment amount of at least ${min_amount}. "
                    f"{len(rows)} matching bookings were returned from the cursor. "
                    "The latest program_log rows are shown below as proof."
                ),
                mode="success"
            )

            messagebox.showinfo(
                "High Value Bookings Found",
                f"The high value booking search completed successfully.\n\n"
                f"Minimum amount: ${min_amount}\n"
                f"Rows found: {len(rows)}\n\n"
                "What happened:\n"
                "- The function opened a database cursor.\n"
                "- It returned bookings whose payment amount matches the filter.\n"
                "- It wrote an audit record to program_log.\n\n"
                "The cursor result appears above and the audit proof appears below."
            )

        except Exception as e:
            try:
                conn.rollback()
                conn.close()

            except Exception:
                pass

            self.handle_error(
                "High Value Booking Finder failed",
                e
            )

    # ------------------------------------------------------------
    # PROCEDURES
    # ------------------------------------------------------------

    def run_assign_agents(self):
        try:
            limit_value = self.get_int(
                self.assign_limit_entry,
                "Limit",
                1
            )

            _, before_count_rows = self.fetch("""
                SELECT COUNT(*) AS unassigned_before
                FROM public.booking
                WHERE agent_id IS NULL;
            """)

            unassigned_before = before_count_rows[0][0]

            _, before_rows = self.fetch("""
                SELECT
                    b.bookingid,
                    CONCAT(c.firstname, ' ', c.lastname) AS customer_name,
                    b.agent_id AS agent_before,
                    b.status
                FROM public.booking b
                JOIN public.customer c
                    ON b.customerid = c.customerid
                WHERE b.agent_id IS NULL
                ORDER BY b.bookingid
                LIMIT %s;
            """, (limit_value,))

            target_ids = [
                row[0]
                for row in before_rows
            ]

            conn = get_db_connection()

            if not conn:
                return

            cursor = conn.cursor()

            cursor.execute(
                "CALL public.pr_assign_agents_to_unassigned_bookings(%s);",
                (limit_value,)
            )

            conn.commit()

            cursor.close()
            conn.close()

            _, after_count_rows = self.fetch("""
                SELECT COUNT(*) AS unassigned_after
                FROM public.booking
                WHERE agent_id IS NULL;
            """)

            unassigned_after = after_count_rows[0][0]
            assigned_now = unassigned_before - unassigned_after

            self.show_main(
                title="Agent Assignment Result",
                columns=("metric", "before", "after", "change"),
                rows=[
                    (
                        "Bookings without agent",
                        unassigned_before,
                        unassigned_after,
                        assigned_now
                    ),
                    (
                        "Requested limit",
                        limit_value,
                        limit_value,
                        ""
                    ),
                    (
                        "Actually assigned now",
                        0,
                        assigned_now,
                        assigned_now
                    ),
                ]
            )

            if target_ids:
                placeholders = ",".join(
                    ["%s"] * len(target_ids)
                )

                evidence_columns, evidence_rows = self.fetch(f"""
                    SELECT
                        b.bookingid,
                        CONCAT(c.firstname, ' ', c.lastname) AS customer_name,
                        b.agent_id,
                        CONCAT(a.first_name, ' ', a.last_name) AS assigned_agent,
                        b.status
                    FROM public.booking b
                    JOIN public.customer c
                        ON b.customerid = c.customerid
                    LEFT JOIN public.agents a
                        ON b.agent_id = a.agent_id
                    WHERE b.bookingid IN ({placeholders})
                    ORDER BY b.bookingid;
                """, tuple(target_ids))

            else:
                evidence_columns = ("message",)
                evidence_rows = [
                    (
                        "No bookings without an agent were found before running the procedure.",
                    )
                ]

            self.show_evidence(
                title="Evidence: selected bookings after assignment",
                columns=tuple(evidence_columns),
                rows=evidence_rows
            )

            self.set_status(
                title="Agents assigned successfully",
                message=(
                    f"The procedure assigned agents to bookings that had no agent. "
                    f"Unassigned bookings changed from {unassigned_before} to {unassigned_after}. "
                    f"Assigned in this run: {assigned_now}."
                ),
                mode="success"
            )

            messagebox.showinfo(
                "Agents Assigned Successfully",
                f"The agent assignment procedure completed successfully.\n\n"
                f"What changed:\n"
                f"- Before: {unassigned_before} bookings had no agent.\n"
                f"- After: {unassigned_after} bookings have no agent.\n"
                f"- Assigned in this run: {assigned_now} bookings.\n\n"
                "The evidence table shows the bookings that were checked after the procedure, including the assigned agent."
            )

        except Exception as e:
            self.handle_error(
                "Agent assignment failed",
                e
            )

    def run_price_update(self):
        try:
            increase = self.get_float(
                self.increase_entry,
                "Increase percent",
                0,
                100
            )

            discount = self.get_float(
                self.discount_entry,
                "Discount percent",
                0,
                99
            )

            limit_value = self.get_int(
                self.price_limit_entry,
                "Limit",
                1
            )

            _, before_rows = self.fetch("""
                SELECT
                    tp.packageid,
                    tp.packagename,
                    tp.price AS old_price,
                    h.hotel_name,
                    h.rating
                FROM public.travelpackage tp
                JOIN public.hotels h
                    ON tp.hotel_id = h.hotel_id
                WHERE h.rating IS NOT NULL
                  AND (h.rating > 4.5 OR h.rating < 3.0)
                ORDER BY tp.packageid
                LIMIT %s;
            """, (limit_value,))

            target_ids = [
                row[0]
                for row in before_rows
            ]

            before_map = {
                row[0]: row
                for row in before_rows
            }

            if not target_ids:
                self.show_main(
                    title="Package Price Update Result",
                    columns=("message",),
                    rows=[
                        (
                            "No matching packages were found.",
                        )
                    ]
                )

                self.show_evidence(
                    title="Evidence",
                    columns=("message",),
                    rows=[
                        (
                            "No change was made.",
                        )
                    ]
                )

                self.set_status(
                    title="No matching packages",
                    message=(
                        "The procedure was not run because there are no matching rows."
                    ),
                    mode="warning"
                )

                return

            conn = get_db_connection()

            if not conn:
                return

            conn.autocommit = True

            cursor = conn.cursor()

            cursor.execute(
                "CALL public.pr_update_package_prices_by_hotel_rating(%s, %s, %s);",
                (increase, discount, limit_value)
            )

            cursor.close()
            conn.close()

            placeholders = ",".join(
                ["%s"] * len(target_ids)
            )

            _, after_rows = self.fetch(f"""
                SELECT
                    tp.packageid,
                    tp.packagename,
                    tp.price AS new_price,
                    h.hotel_name,
                    h.rating
                FROM public.travelpackage tp
                JOIN public.hotels h
                    ON tp.hotel_id = h.hotel_id
                WHERE tp.packageid IN ({placeholders})
                ORDER BY tp.packageid;
            """, tuple(target_ids))

            comparison = []

            for after in after_rows:
                package_id = after[0]
                before = before_map.get(package_id)

                if not before:
                    continue

                old_price = before[2]
                new_price = after[2]

                change = (
                    new_price - old_price
                    if old_price is not None and new_price is not None
                    else None
                )

                comparison.append(
                    (
                        package_id,
                        after[1],
                        after[3],
                        after[4],
                        old_price,
                        new_price,
                        change
                    )
                )

            changed_count = sum(
                1
                for row in comparison
                if row[4] != row[5]
            )

            self.show_main(
                title="Package Price Update - Old Price vs New Price",
                columns=(
                    "package_id",
                    "package_name",
                    "hotel",
                    "rating",
                    "old_price",
                    "new_price",
                    "change"
                ),
                rows=comparison
            )

            log_columns, log_rows = self.latest_logs(
                program_name="pr_update_package_prices_by_hotel_rating",
                limit=10
            )

            self.show_evidence(
                title="Evidence: program_log after price update",
                columns=tuple(log_columns),
                rows=log_rows
            )

            self.set_status(
                title="Package prices updated successfully",
                message=(
                    f"The procedure updated package prices according to hotel rating. "
                    f"High-rated hotels can increase the package price, and low-rated hotels can create a discount. "
                    f"Prices changed for {changed_count} packages."
                ),
                mode="success"
            )

            messagebox.showinfo(
                "Package Prices Updated Successfully",
                f"The package price update procedure completed successfully.\n\n"
                f"What changed:\n"
                f"- Packages checked: {len(comparison)}\n"
                f"- Prices changed: {changed_count}\n\n"
                "The main table shows the old price, the new price and the exact change for each package.\n"
                "The evidence table shows the latest rows from program_log."
            )

        except Exception as e:
            self.handle_error(
                "Package price update failed",
                e
            )

    # ------------------------------------------------------------
    # CUSTOM MANAGER QUERY
    # ------------------------------------------------------------

    def run_custom_manager_query(self):
        try:
            query = self.custom_query_textbox.get("1.0", "end").strip()

            if not query:
                raise ValueError("Please write a SELECT query first.")

            query_clean = query.strip()

            if query_clean.endswith(";"):
                query_clean = query_clean[:-1].strip()

            if ";" in query_clean:
                raise ValueError(
                    "Only one SELECT query is allowed. Please remove extra semicolons."
                )

            lowered_query = query_clean.lower().strip()

            if not (
                lowered_query.startswith("select")
                or lowered_query.startswith("with")
            ):
                raise ValueError(
                    "Only SELECT queries are allowed in this screen."
                )

            blocked_words = [
                "insert ",
                "update ",
                "delete ",
                "drop ",
                "alter ",
                "create ",
                "truncate ",
                "call ",
                "do ",
                "grant ",
                "revoke "
            ]

            for word in blocked_words:
                if word in lowered_query:
                    raise ValueError(
                        "This custom query screen is read-only. "
                        "INSERT, UPDATE, DELETE, CALL and other changing commands are not allowed."
                    )

            conn = get_db_connection()

            if not conn:
                return

            try:
                cursor = conn.cursor()

                cursor.execute("BEGIN READ ONLY;")
                cursor.execute(query_clean)

                rows = cursor.fetchmany(200)
                columns = [
                    desc[0]
                    for desc in cursor.description
                ]

                cursor.execute("ROLLBACK;")

                cursor.close()
                conn.close()

            except Exception as e:
                conn.rollback()
                conn.close()
                raise e

            self.show_main(
                title="Custom Manager Query Result",
                columns=tuple(columns),
                rows=rows
            )

            self.show_evidence(
                title="Custom Query Explanation",
                columns=("explanation",),
                rows=[
                    (
                        "The manager wrote and ran a custom read-only SELECT query.",
                    ),
                    (
                        "The query was executed inside a read-only transaction, so it cannot change the database.",
                    ),
                    (
                        "For safety and performance, only the first 200 rows are displayed.",
                    ),
                ]
            )

            self.set_status(
                title="Custom query completed successfully",
                message=(
                    f"The custom SELECT query ran successfully. "
                    f"{len(rows)} rows are displayed, up to a maximum of 200. "
                    "No database changes were made."
                ),
                mode="success"
            )

            messagebox.showinfo(
                "Custom Query Completed",
                "The custom SELECT query ran successfully.\n\n"
                f"Rows displayed: {len(rows)}\n\n"
                "This action is read-only and did not change the database."
            )

        except Exception as e:
            self.handle_error(
                "Custom manager query failed",
                e
            )

    # ------------------------------------------------------------
    # AUDIT SCREENS
    # ------------------------------------------------------------

    def show_program_log(self):
        try:
            columns, rows = self.latest_logs(
                program_name=None,
                limit=50
            )

            self.show_main(
                title="Latest Program Log",
                columns=tuple(columns),
                rows=rows
            )

            self.show_evidence(
                title="Audit",
                columns=("message",),
                rows=[
                    (
                        "program_log stores audit records for functions and procedures.",
                    )
                ]
            )

            self.set_status(
                title="Program log loaded",
                message=f"Loaded {len(rows)} latest log rows.",
                mode="success"
            )

        except Exception as e:
            self.handle_error(
                "Program Log query failed",
                e
            )

    def show_summary_history(self):
        try:
            columns, rows = self.fetch("""
                SELECT
                    summary_id,
                    customerid,
                    customer_full_name,
                    total_bookings,
                    confirmed_bookings,
                    cancelled_bookings,
                    failed_payments,
                    total_payment_amount,
                    generated_at
                FROM public.customer_summary_history
                ORDER BY summary_id DESC
                LIMIT 50;
            """)

            self.show_main(
                title="Customer Summary History",
                columns=tuple(columns),
                rows=rows
            )

            self.show_evidence(
                title="Audit",
                columns=("message",),
                rows=[
                    (
                        "This table is filled by the Customer Booking Summary Report function.",
                    )
                ]
            )

            self.set_status(
                title="Summary history loaded",
                message=f"Loaded {len(rows)} rows.",
                mode="success"
            )

        except Exception as e:
            self.handle_error(
                "Customer Summary History query failed",
                e
            )

    # ------------------------------------------------------------
    # ERROR HANDLING
    # ------------------------------------------------------------

    def handle_error(self, title, error):
        self.set_status(
            title=title,
            message=str(error),
            mode="error"
        )

        self.show_main(
            title="Error",
            columns=("error_message",),
            rows=[
                (
                    str(error),
                )
            ]
        )

        self.show_evidence(
            title="What to check",
            columns=("check", "details"),
            rows=[
                (
                    "Database objects",
                    "Make sure all functions and procedures exist in DB_SKYBOUND."
                ),
                (
                    "Function names",
                    "Expected: fn_customer_booking_summary, fn_high_value_bookings_cursor."
                ),
                (
                    "Procedure names",
                    "Expected: pr_assign_agents_to_unassigned_bookings, pr_update_package_prices_by_hotel_rating."
                ),
                (
                    "Audit tables",
                    "Expected: program_log and customer_summary_history."
                ),
            ]
        )

        messagebox.showerror(
            title,
            str(error)
        )