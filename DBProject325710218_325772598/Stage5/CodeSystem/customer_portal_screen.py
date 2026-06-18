import customtkinter as ctk
from tkinter import ttk, messagebox
from database import get_db_connection


class CustomerPortalScreen(ctk.CTkToplevel):
    def __init__(self, parent, customer_id, on_switch_to_admin=None):
        super().__init__(parent)

        self.customer_id = customer_id
        self.on_switch_to_admin = on_switch_to_admin

        self.customer_data = None

        # Package booking data
        self.package_names_map = {}
        self.selected_package_option = None
        self.date_option_widgets = []

        # Flight-only booking data
        self.flight_options_map = {}
        self.selected_flight_option = None

        self.title("SkyBound - Customer Portal")
        self.geometry("1180x820")
        self.resizable(False, False)
        self.configure(fg_color="#F6F8FC")
        self.grab_set()

        if not self.load_customer_data():
            self.destroy()
            return

        self.build_screen()
        self.load_package_names()
        self.load_available_flights()
        self.load_customer_bookings()

    # ------------------------------------------------------------
    # Customer Data
    # ------------------------------------------------------------

    def load_customer_data(self):
        conn = get_db_connection()
        if not conn:
            return False

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    customerid,
                    firstname,
                    lastname,
                    phone,
                    email,
                    country,
                    passportnumber,
                    birth_date
                FROM public.customer
                WHERE customerid = %s;
            """, (self.customer_id,))

            row = cursor.fetchone()

            cursor.close()
            conn.close()

            if not row:
                messagebox.showerror(
                    "Customer Not Found",
                    f"No customer was found with ID {self.customer_id}."
                )
                return False

            self.customer_data = {
                "customerid": row[0],
                "firstname": row[1],
                "lastname": row[2],
                "phone": row[3],
                "email": row[4],
                "country": row[5],
                "passportnumber": row[6],
                "birth_date": row[7]
            }

            return True

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Failed to load customer data:\n{e}"
            )
            return False

    # ------------------------------------------------------------
    # Main Layout
    # ------------------------------------------------------------

    def build_screen(self):
        self.build_header()

        self.main_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#F6F8FC",
            corner_radius=0
        )
        self.main_frame.pack(fill="both", expand=True, padx=28, pady=20)

        self.content_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )
        self.content_frame.pack(fill="both", expand=True)

        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(1, weight=1)

        self.build_customer_info_panel()
        self.build_package_selection_panel()
        self.build_flight_only_panel()
        self.build_bookings_panel()

    def build_header(self):
        header = ctk.CTkFrame(
            self,
            height=70,
            fg_color="#FFFFFF",
            corner_radius=0
        )
        header.pack(fill="x", side="top")
        header.pack_propagate(False)

        logo_frame = ctk.CTkFrame(header, fg_color="transparent")
        logo_frame.pack(side="left", padx=28, pady=14)

        ctk.CTkLabel(
            logo_frame,
            text="✈️",
            width=40,
            height=40,
            fg_color="#5B3DF5",
            corner_radius=12,
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=22, weight="bold")
        ).pack(side="left", padx=(0, 10))

        ctk.CTkLabel(
            logo_frame,
            text="SKYBOUND",
            font=ctk.CTkFont(size=21, weight="bold"),
            text_color="#231A5A"
        ).pack(side="left")

        customer_name = (
            f"{self.customer_data['firstname']} "
            f"{self.customer_data['lastname']}"
        )

        user_frame = ctk.CTkFrame(header, fg_color="transparent")
        user_frame.pack(side="right", padx=28, pady=14)

        ctk.CTkLabel(
            user_frame,
            text=customer_name,
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#231A5A"
        ).pack(side="left", padx=(0, 12))

        ctk.CTkLabel(
            user_frame,
            text=f"Customer ID: {self.customer_id}",
            font=ctk.CTkFont(size=11),
            text_color="#64748B"
        ).pack(side="left", padx=(0, 12))

        ctk.CTkButton(
            user_frame,
            text="Switch to Admin",
            width=125,
            height=34,
            fg_color="#EEF2FF",
            hover_color="#DDD6FE",
            text_color="#5B3DF5",
            font=ctk.CTkFont(size=11, weight="bold"),
            command=self.switch_to_admin
        ).pack(side="left")

    # ------------------------------------------------------------
    # Customer Details Panel
    # ------------------------------------------------------------

    def build_customer_info_panel(self):
        info_panel = ctk.CTkFrame(
            self.content_frame,
            fg_color="#FFFFFF",
            corner_radius=18,
            border_width=1,
            border_color="#E2E8F0"
        )
        info_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 12),
            pady=(0, 18)
        )

        ctk.CTkLabel(
            info_panel,
            text="👤 Customer Details",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#231A5A"
        ).pack(anchor="w", padx=22, pady=(20, 12))

        details = [
            ("Full Name", f"{self.customer_data['firstname']} {self.customer_data['lastname']}"),
            ("Email", self.customer_data["email"]),
            ("Phone", self.customer_data["phone"]),
            ("Country", self.customer_data["country"]),
            ("Passport Number", self.customer_data["passportnumber"]),
            ("Birth Date", self.customer_data["birth_date"]),
        ]

        for label, value in details:
            self.create_detail_row(info_panel, label, value)

    def create_detail_row(self, parent, label, value):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", padx=22, pady=4)

        ctk.CTkLabel(
            row,
            text=f"{label}:",
            width=140,
            anchor="w",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(side="left")

        ctk.CTkLabel(
            row,
            text=str(value) if value is not None else "None",
            anchor="w",
            font=ctk.CTkFont(size=12),
            text_color="#1E293B"
        ).pack(side="left", fill="x", expand=True)

    # ------------------------------------------------------------
    # Package Booking Panel
    # ------------------------------------------------------------

    def build_package_selection_panel(self):
        selection_panel = ctk.CTkFrame(
            self.content_frame,
            fg_color="#FFFFFF",
            corner_radius=18,
            border_width=1,
            border_color="#E2E8F0"
        )
        selection_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(12, 0),
            pady=(0, 18)
        )

        ctk.CTkLabel(
            selection_panel,
            text="🧳 Choose a Travel Package",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#231A5A"
        ).pack(anchor="w", padx=22, pady=(20, 6))

        ctk.CTkLabel(
            selection_panel,
            text="First choose a package name. Then select one of its available date options.",
            font=ctk.CTkFont(size=12),
            text_color="#64748B",
            wraplength=500,
            justify="left"
        ).pack(anchor="w", padx=22, pady=(0, 14))

        ctk.CTkLabel(
            selection_panel,
            text="Package Name",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(anchor="w", padx=22, pady=(0, 4))

        self.package_name_combo = ctk.CTkComboBox(
            selection_panel,
            values=[],
            height=38,
            corner_radius=10,
            fg_color="#F8FAFC",
            border_color="#CBD5E1",
            button_color="#5B3DF5",
            button_hover_color="#4C2FE8",
            command=self.on_package_name_selected
        )
        self.package_name_combo.pack(fill="x", padx=22, pady=(0, 8))

        self.package_summary_label = ctk.CTkLabel(
            selection_panel,
            text="Choose a package to view available dates.",
            font=ctk.CTkFont(size=11),
            text_color="#64748B",
            wraplength=500,
            justify="left"
        )
        self.package_summary_label.pack(anchor="w", padx=22, pady=(0, 12))

        ctk.CTkLabel(
            selection_panel,
            text="Available Dates",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(anchor="w", padx=22, pady=(0, 4))

        self.date_options_frame = ctk.CTkScrollableFrame(
            selection_panel,
            height=170,
            fg_color="#F8FAFC",
            corner_radius=12
        )
        self.date_options_frame.pack(fill="x", padx=22, pady=(0, 12))

        self.selected_option_label = ctk.CTkLabel(
            selection_panel,
            text="No package date option selected.",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="#5B3DF5",
            wraplength=500,
            justify="left"
        )
        self.selected_option_label.pack(anchor="w", padx=22, pady=(0, 10))

        travelers_frame = ctk.CTkFrame(selection_panel, fg_color="transparent")
        travelers_frame.pack(fill="x", padx=22, pady=(0, 12))

        ctk.CTkLabel(
            travelers_frame,
            text="Travelers Count",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(anchor="w")

        self.travelers_entry = ctk.CTkEntry(
            travelers_frame,
            height=36,
            corner_radius=10,
            fg_color="#F8FAFC",
            border_color="#CBD5E1",
            placeholder_text="Example: 1"
        )
        self.travelers_entry.pack(fill="x", pady=(4, 0))
        self.travelers_entry.insert(0, "1")

        ctk.CTkButton(
            selection_panel,
            text="Create Package Booking",
            height=44,
            corner_radius=12,
            fg_color="#5B3DF5",
            hover_color="#4C2FE8",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.create_pending_booking
        ).pack(fill="x", padx=22, pady=(0, 18))

    def load_package_names(self):
        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    packagename,
                    COUNT(*) AS available_dates,
                    MIN(price) AS min_price,
                    MAX(price) AS max_price
                FROM public.travelpackage
                GROUP BY packagename
                ORDER BY packagename;
            """)

            rows = cursor.fetchall()

            self.package_names_map.clear()
            combo_values = []

            for row in rows:
                package_name = row[0]
                available_dates = row[1]
                min_price = row[2]
                max_price = row[3]

                self.package_names_map[package_name] = {
                    "packagename": package_name,
                    "available_dates": available_dates,
                    "min_price": min_price,
                    "max_price": max_price
                }

                combo_values.append(package_name)

            self.package_name_combo.configure(values=combo_values)

            if combo_values:
                self.package_name_combo.set(combo_values[0])
                self.on_package_name_selected(combo_values[0])
            else:
                self.package_name_combo.set("No packages found")
                self.update_package_summary(None)

            cursor.close()
            conn.close()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Failed to load package names:\n{e}"
            )

    def load_package_date_options(self, package_name):
        conn = get_db_connection()
        if not conn:
            return []

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    tp.packageid,
                    tp.packagename,
                    tp.startdate,
                    tp.enddate,
                    tp.price,
                    tp.flight_id,

                    COALESCE(origin.city, 'None') AS origin_city,
                    COALESCE(final.city, 'None') AS final_city,
                    f.departuredate,
                    f.departuretime,
                    f.arrivaldate,
                    f.arrivaltime,
                    f.airline

                FROM public.travelpackage tp
                LEFT JOIN public.flight f
                    ON tp.flight_id = f.flightid
                LEFT JOIN public.destination origin
                    ON f.origindestinationid = origin.destinationid
                LEFT JOIN public.destination final
                    ON f.finaldestinationid = final.destinationid

                WHERE tp.packagename = %s

                ORDER BY tp.startdate NULLS LAST, tp.enddate NULLS LAST, tp.packageid;
            """, (package_name,))

            rows = cursor.fetchall()

            options = []

            for row in rows:
                options.append({
                    "packageid": row[0],
                    "packagename": row[1],
                    "startdate": row[2],
                    "enddate": row[3],
                    "price": row[4],
                    "flight_id": row[5],
                    "origin_city": row[6],
                    "final_city": row[7],
                    "departuredate": row[8],
                    "departuretime": row[9],
                    "arrivaldate": row[10],
                    "arrivaltime": row[11],
                    "airline": row[12]
                })

            cursor.close()
            conn.close()

            return options

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Failed to load package dates:\n{e}"
            )
            return []

    def on_package_name_selected(self, selected_package_name):
        package_info = self.package_names_map.get(selected_package_name)

        self.selected_package_option = None
        self.selected_option_label.configure(text="No package date option selected.")

        if not package_info:
            self.update_package_summary(None)
            self.clear_date_options()
            return

        self.update_package_summary(package_info)

        date_options = self.load_package_date_options(
            package_info["packagename"]
        )

        self.display_date_options(date_options)

    def update_package_summary(self, package_info):
        if not package_info:
            self.package_summary_label.configure(
                text="No package information available."
            )
            return

        min_price = package_info["min_price"]
        max_price = package_info["max_price"]

        if min_price == max_price:
            price_text = f"${min_price}"
        else:
            price_text = f"${min_price} - ${max_price}"

        self.package_summary_label.configure(
            text=(
                f"Available date options: {package_info['available_dates']}\n"
                f"Price range: {price_text}"
            )
        )

    def clear_date_options(self):
        for widget in self.date_options_frame.winfo_children():
            widget.destroy()

        self.date_option_widgets.clear()

    def display_date_options(self, date_options):
        self.clear_date_options()

        if not date_options:
            ctk.CTkLabel(
                self.date_options_frame,
                text="No available dates were found for this package.",
                font=ctk.CTkFont(size=12),
                text_color="#64748B"
            ).pack(anchor="w", padx=10, pady=10)
            return

        for option in date_options:
            self.create_date_option_card(option)

    def create_date_option_card(self, option):
        card = ctk.CTkFrame(
            self.date_options_frame,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )
        card.pack(fill="x", padx=6, pady=6)

        top_row = ctk.CTkFrame(card, fg_color="transparent")
        top_row.pack(fill="x", padx=12, pady=(10, 4))

        dates_text = (
            f"📅 {option['startdate'] or 'None'} "
            f"→ {option['enddate'] or 'None'}"
        )

        ctk.CTkLabel(
            top_row,
            text=dates_text,
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#231A5A"
        ).pack(side="left")

        ctk.CTkLabel(
            top_row,
            text=f"${option['price']}",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#5B3DF5"
        ).pack(side="right")

        flight_text = self.build_package_flight_text(option)

        ctk.CTkLabel(
            card,
            text=flight_text,
            font=ctk.CTkFont(size=11),
            text_color="#64748B",
            wraplength=430,
            justify="left"
        ).pack(anchor="w", padx=12, pady=(0, 8))

        ctk.CTkButton(
            card,
            text="Select This Date",
            height=30,
            corner_radius=8,
            fg_color="#EEF2FF",
            hover_color="#DDD6FE",
            text_color="#5B3DF5",
            font=ctk.CTkFont(size=11, weight="bold"),
            command=lambda selected=option: self.select_date_option(selected)
        ).pack(fill="x", padx=12, pady=(0, 10))

        self.date_option_widgets.append(card)

    def build_package_flight_text(self, option):
        if not option["flight_id"]:
            return "Flight: None"

        airline_text = option["airline"] if option["airline"] else "None"

        return (
            f"Flight: {option['origin_city']} → {option['final_city']} | "
            f"Departure: {option['departuredate'] or 'None'} "
            f"{option['departuretime'] or ''} | "
            f"Airline: {airline_text}"
        )

    def select_date_option(self, option):
        self.selected_package_option = option

        self.selected_option_label.configure(
            text=(
                f"Selected: {option['packagename']} | "
                f"{option['startdate']} → {option['enddate']} | "
                f"${option['price']}"
            )
        )

    # ------------------------------------------------------------
    # Flight Only Booking Panel
    # ------------------------------------------------------------

    def build_flight_only_panel(self):
        flight_panel = ctk.CTkFrame(
            self.content_frame,
            fg_color="#FFFFFF",
            corner_radius=18,
            border_width=1,
            border_color="#E2E8F0"
        )
        flight_panel.grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="nsew",
            pady=(0, 18)
        )

        ctk.CTkLabel(
            flight_panel,
            text="✈️ Book a Flight Only",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#231A5A"
        ).pack(anchor="w", padx=22, pady=(18, 6))

        ctk.CTkLabel(
            flight_panel,
            text="Choose a flight independently, without selecting a travel package.",
            font=ctk.CTkFont(size=12),
            text_color="#64748B"
        ).pack(anchor="w", padx=22, pady=(0, 14))

        self.flight_only_combo = ctk.CTkComboBox(
            flight_panel,
            values=[],
            height=38,
            corner_radius=10,
            fg_color="#F8FAFC",
            border_color="#CBD5E1",
            button_color="#5B3DF5",
            button_hover_color="#4C2FE8",
            command=self.on_flight_only_selected
        )
        self.flight_only_combo.pack(fill="x", padx=22, pady=(0, 10))

        self.flight_only_details_label = ctk.CTkLabel(
            flight_panel,
            text="Flight details will appear here.",
            font=ctk.CTkFont(size=11),
            text_color="#64748B",
            wraplength=1000,
            justify="left"
        )
        self.flight_only_details_label.pack(anchor="w", padx=22, pady=(0, 12))

        travelers_frame = ctk.CTkFrame(flight_panel, fg_color="transparent")
        travelers_frame.pack(fill="x", padx=22, pady=(0, 12))

        ctk.CTkLabel(
            travelers_frame,
            text="Travelers Count",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(anchor="w")

        self.flight_travelers_entry = ctk.CTkEntry(
            travelers_frame,
            height=36,
            corner_radius=10,
            fg_color="#F8FAFC",
            border_color="#CBD5E1",
            placeholder_text="Example: 1"
        )
        self.flight_travelers_entry.pack(fill="x", pady=(4, 0))
        self.flight_travelers_entry.insert(0, "1")

        payment_row = ctk.CTkFrame(flight_panel, fg_color="transparent")
        payment_row.pack(fill="x", padx=22, pady=(10, 12))

        payment_row.grid_columnconfigure(0, weight=1)
        payment_row.grid_columnconfigure(1, weight=1)
        payment_row.grid_columnconfigure(2, weight=1)

        # Booking Status
        status_frame = ctk.CTkFrame(payment_row, fg_color="transparent")
        status_frame.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        ctk.CTkLabel(
            status_frame,
            text="Booking Status",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(anchor="w")

        self.flight_booking_status_combo = ctk.CTkComboBox(
            status_frame,
            values=["Pending", "Confirmed", "Cancelled"],
            height=36,
            corner_radius=10,
            fg_color="#F8FAFC",
            border_color="#CBD5E1",
            button_color="#5B3DF5",
            button_hover_color="#4C2FE8"
        )
        self.flight_booking_status_combo.pack(fill="x", pady=(4, 0))
        self.flight_booking_status_combo.set("Pending")

        # Payment Method
        method_frame = ctk.CTkFrame(payment_row, fg_color="transparent")
        method_frame.grid(row=0, column=1, sticky="ew", padx=8)

        ctk.CTkLabel(
            method_frame,
            text="Payment Method",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(anchor="w")

        self.flight_payment_method_combo = ctk.CTkComboBox(
            method_frame,
            values=["Credit Card", "PayPal", "Cash"],
            height=36,
            corner_radius=10,
            fg_color="#F8FAFC",
            border_color="#CBD5E1",
            button_color="#5B3DF5",
            button_hover_color="#4C2FE8"
        )
        self.flight_payment_method_combo.pack(fill="x", pady=(4, 0))
        self.flight_payment_method_combo.set("Credit Card")

        # Payment Status
        payment_status_frame = ctk.CTkFrame(payment_row, fg_color="transparent")
        payment_status_frame.grid(row=0, column=2, sticky="ew", padx=(8, 0))

        ctk.CTkLabel(
            payment_status_frame,
            text="Payment Status",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#475569"
        ).pack(anchor="w")

        self.flight_payment_status_combo = ctk.CTkComboBox(
            payment_status_frame,
            values=["Pending", "Paid", "Failed"],
            height=36,
            corner_radius=10,
            fg_color="#F8FAFC",
            border_color="#CBD5E1",
            button_color="#5B3DF5",
            button_hover_color="#4C2FE8"
        )
        self.flight_payment_status_combo.pack(fill="x", pady=(4, 0))
        self.flight_payment_status_combo.set("Pending")

        ctk.CTkButton(
            flight_panel,
            text="Create Flight Booking",
            height=44,
            corner_radius=12,
            fg_color="#1F6AA5",
            hover_color="#144973",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.create_flight_only_booking
        ).pack(fill="x", padx=22, pady=(0, 18))

    def load_available_flights(self):
        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    f.flightid,
                    COALESCE(origin.city, 'None') AS origin_city,
                    COALESCE(final.city, 'None') AS final_city,
                    f.departuredate,
                    f.departuretime,
                    f.arrivaldate,
                    f.arrivaltime,
                    f.price,
                    f.airline
                FROM public.flight f
                LEFT JOIN public.destination origin
                    ON f.origindestinationid = origin.destinationid
                LEFT JOIN public.destination final
                    ON f.finaldestinationid = final.destinationid
                ORDER BY f.departuredate NULLS LAST, f.flightid;
            """)

            rows = cursor.fetchall()

            self.flight_options_map.clear()
            combo_values = []

            for row in rows:
                flight_id = row[0]
                origin_city = row[1]
                final_city = row[2]
                departure_date = row[3]
                departure_time = row[4]
                arrival_date = row[5]
                arrival_time = row[6]
                price = row[7]
                airline = row[8]

                display_text = (
                    f"{origin_city} → {final_city} | "
                    f"{departure_date or 'None'} {departure_time or ''} | "
                    f"${price or 'None'}"
                )

                self.flight_options_map[display_text] = {
                    "flightid": flight_id,
                    "origin_city": origin_city,
                    "final_city": final_city,
                    "departure_date": departure_date,
                    "departure_time": departure_time,
                    "arrival_date": arrival_date,
                    "arrival_time": arrival_time,
                    "price": price,
                    "airline": airline
                }

                combo_values.append(display_text)

            self.flight_only_combo.configure(values=combo_values)

            if combo_values:
                self.flight_only_combo.set(combo_values[0])
                self.on_flight_only_selected(combo_values[0])
            else:
                self.flight_only_combo.set("No flights found")
                self.flight_only_details_label.configure(
                    text="No flights were found."
                )

            cursor.close()
            conn.close()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Failed to load available flights:\n{e}"
            )

    def on_flight_only_selected(self, selected_value):
        flight = self.flight_options_map.get(selected_value)

        if not flight:
            self.selected_flight_option = None
            self.flight_only_details_label.configure(
                text="No flight details available."
            )
            return

        self.selected_flight_option = flight

        airline_text = flight["airline"] if flight["airline"] else "None"

        self.flight_only_details_label.configure(
            text=(
                f"Route: {flight['origin_city']} → {flight['final_city']}\n"
                f"Departure: {flight['departure_date'] or 'None'} {flight['departure_time'] or ''}\n"
                f"Arrival: {flight['arrival_date'] or 'None'} {flight['arrival_time'] or ''}\n"
                f"Airline: {airline_text}\n"
                f"Price: ${flight['price'] or 'None'}"
            )
        )

    # ------------------------------------------------------------
    # Customer Bookings Table
    # ------------------------------------------------------------

    def build_bookings_panel(self):
        bookings_panel = ctk.CTkFrame(
            self.content_frame,
            fg_color="#FFFFFF",
            corner_radius=18,
            border_width=1,
            border_color="#E2E8F0"
        )
        bookings_panel.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="nsew"
        )

        ctk.CTkLabel(
            bookings_panel,
            text="📋 Customer Bookings",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#231A5A"
        ).pack(anchor="w", padx=22, pady=(18, 8))

        table_frame = ctk.CTkFrame(
            bookings_panel,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#E2E8F0"
        )
        table_frame.pack(fill="both", expand=True, padx=22, pady=(0, 20))

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Customer.Treeview",
            background="#FFFFFF",
            foreground="#1E293B",
            rowheight=36,
            fieldbackground="#FFFFFF",
            font=("Segoe UI", 10),
            borderwidth=0
        )

        style.configure(
            "Customer.Treeview.Heading",
            background="#F1F5F9",
            foreground="#475569",
            font=("Segoe UI", 10, "bold"),
            rowheight=34,
            borderwidth=0
        )

        self.bookings_tree = ttk.Treeview(
            table_frame,
            columns=("id", "date", "status", "package", "flight", "amount", "travelers"),
            show="headings",
            style="Customer.Treeview"
        )

        self.bookings_tree.heading("id", text="Booking ID", anchor="w")
        self.bookings_tree.heading("date", text="Date", anchor="w")
        self.bookings_tree.heading("status", text="Status", anchor="w")
        self.bookings_tree.heading("package", text="Package", anchor="w")
        self.bookings_tree.heading("flight", text="Flight", anchor="w")
        self.bookings_tree.heading("amount", text="Payment", anchor="w")
        self.bookings_tree.heading("travelers", text="Travelers", anchor="w")

        self.bookings_tree.column("id", width=90, anchor="w")
        self.bookings_tree.column("date", width=110, anchor="w")
        self.bookings_tree.column("status", width=110, anchor="w")
        self.bookings_tree.column("package", width=220, anchor="w")
        self.bookings_tree.column("flight", width=280, anchor="w")
        self.bookings_tree.column("amount", width=120, anchor="w")
        self.bookings_tree.column("travelers", width=90, anchor="w")

        # --- שדרוג לפס גלילה מודרני מבית CustomTkinter (שונה) ---
        scrollbar = ctk.CTkScrollbar(
            table_frame,
            orientation="vertical",
            command=self.bookings_tree.yview,
            fg_color="transparent",    # רקע שקוף ומשתלב
            button_color="#CBD5E1",    # צבע גלגלת עדין במצב מנוחה
            button_hover_color="#5B3DF5", # הופך לסגול מודרני במעבר עכבר
            width=10                   # רוחב דק ואסתטי
        )
        self.bookings_tree.configure(yscrollcommand=scrollbar.set)

        self.bookings_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y", padx=(2, 0)) # מרווח קל מהטבלה

    def load_customer_bookings(self):
        for item in self.bookings_tree.get_children():
            self.bookings_tree.delete(item)

        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    b.bookingid,
                    b.bookingdate,
                    b.status,
                    COALESCE(tp.packagename, 'None') AS package_name,
                    CONCAT(
                        COALESCE(origin.city, 'None'),
                        ' → ',
                        COALESCE(final.city, 'None')
                    ) AS flight_route,
                    COALESCE(pay.amount::text, 'None') AS payment_amount,
                    COALESCE(b.travelers_count::text, 'None') AS travelers_count
                FROM public.booking b
                LEFT JOIN public.travelpackage tp
                    ON b.packageid = tp.packageid
                LEFT JOIN public.flight f
                    ON b.flightid = f.flightid
                LEFT JOIN public.destination origin
                    ON f.origindestinationid = origin.destinationid
                LEFT JOIN public.destination final
                    ON f.finaldestinationid = final.destinationid
                LEFT JOIN public.payment pay
                    ON b.paymentid = pay.paymentid
                WHERE b.customerid = %s
                ORDER BY b.bookingdate DESC, b.bookingid DESC;
            """, (self.customer_id,))

            rows = cursor.fetchall()

            for index, row in enumerate(rows):
                tag = "even" if index % 2 == 0 else "odd"

                self.bookings_tree.insert(
                    "",
                    "end",
                    values=row,
                    tags=(tag,)
                )

            self.bookings_tree.tag_configure("even", background="#FFFFFF")
            self.bookings_tree.tag_configure("odd", background="#F8FAFC")

            cursor.close()
            conn.close()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Failed to load customer bookings:\n{e}"
            )

    # ------------------------------------------------------------
    # Create Package Booking
    # ------------------------------------------------------------

    def create_pending_booking(self):
        if not self.selected_package_option:
            messagebox.showerror(
                "Missing Date Selection",
                "Please choose one of the available package dates."
            )
            return

        option = self.selected_package_option

        if not option["flight_id"]:
            messagebox.showerror(
                "Missing Flight",
                "The selected package date does not have a linked flight."
            )
            return

        travelers_value = self.travelers_entry.get().strip()

        try:
            travelers_count = int(travelers_value)

            if travelers_count <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Travelers Count",
                "Travelers count must be a positive number."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Booking",
            "Create a new pending package booking for this customer?\n\n"
            f"Customer ID: {self.customer_id}\n"
            f"Package: {option['packagename']}\n"
            f"Dates: {option['startdate']} → {option['enddate']}\n"
            f"Price: ${option['price']}\n"
            f"Travelers: {travelers_count}"
        )

        if not confirm:
            return

        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT COALESCE(MAX(bookingid), 0) + 1
                FROM public.booking;
            """)

            new_booking_id = cursor.fetchone()[0]

            cursor.execute("""
                INSERT INTO public.booking (
                    bookingid,
                    bookingdate,
                    status,
                    flightid,
                    customerid,
                    packageid,
                    paymentid,
                    travelers_count,
                    agent_id
                )
                VALUES (
                    %s,
                    CURRENT_DATE,
                    'Pending',
                    %s,
                    %s,
                    %s,
                    NULL,
                    %s,
                    NULL
                );
            """, (
                new_booking_id,
                option["flight_id"],
                self.customer_id,
                option["packageid"],
                travelers_count
            ))

            conn.commit()

            cursor.close()
            conn.close()

            messagebox.showinfo(
                "Booking Created",
                f"Pending package booking #{new_booking_id} was created successfully.\n\n"
                "The booking was added without payment and without an assigned agent."
            )

            self.load_customer_bookings()

        except Exception as e:
            conn.rollback()
            conn.close()

            messagebox.showerror(
                "Booking Error",
                f"Failed to create package booking:\n{e}"
            )

    # ------------------------------------------------------------
    # Create Flight Only Booking with Payment
    # ------------------------------------------------------------

    def create_flight_only_booking(self):
        if not self.selected_flight_option:
            messagebox.showerror(
                "Missing Flight",
                "Please choose a valid flight."
            )
            return

        flight = self.selected_flight_option

        travelers_value = self.flight_travelers_entry.get().strip()

        try:
            travelers_count = int(travelers_value)

            if travelers_count <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Travelers Count",
                "Travelers count must be a positive number."
            )
            return

        flight_price = flight.get("price")

        if flight_price is None:
            messagebox.showerror(
                "Missing Price",
                "This flight does not have a price, so a payment cannot be created."
            )
            return

        total_amount = flight_price * travelers_count

        if total_amount <= 0:
            messagebox.showerror(
                "Invalid Payment Amount",
                "The calculated payment amount must be greater than 0."
            )
            return

        booking_status = self.flight_booking_status_combo.get()
        payment_method = self.flight_payment_method_combo.get()
        payment_status = self.flight_payment_status_combo.get()

        confirm = messagebox.askyesno(
            "Confirm Flight Booking",
            "Create a new flight booking for this customer?\n\n"
            f"Customer ID: {self.customer_id}\n"
            f"Flight: {flight['origin_city']} → {flight['final_city']}\n"
            f"Departure: {flight['departure_date']} {flight['departure_time']}\n"
            f"Travelers: {travelers_count}\n"
            f"Booking Status: {booking_status}\n"
            f"Payment Method: {payment_method}\n"
            f"Payment Status: {payment_status}\n"
            f"Payment Amount: ${total_amount}\n\n"
            "This booking will not be linked to a travel package and will not have an assigned agent."
        )

        if not confirm:
            return

        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            # Generate a new Payment ID
            cursor.execute("""
                SELECT COALESCE(MAX(paymentid), 0) + 1
                FROM public.payment;
            """)

            new_payment_id = cursor.fetchone()[0]

            # Create payment record
            cursor.execute("""
                INSERT INTO public.payment (
                    paymentid,
                    payment_method,
                    amount,
                    paymentdate,
                    payment_status
                )
                VALUES (
                    %s,
                    %s,
                    %s,
                    CURRENT_DATE,
                    %s
                );
            """, (
                new_payment_id,
                payment_method,
                total_amount,
                payment_status
            ))

            # Generate a new Booking ID
            cursor.execute("""
                SELECT COALESCE(MAX(bookingid), 0) + 1
                FROM public.booking;
            """)

            new_booking_id = cursor.fetchone()[0]

            # Create booking record
            cursor.execute("""
                INSERT INTO public.booking (
                    bookingid,
                    bookingdate,
                    status,
                    flightid,
                    customerid,
                    packageid,
                    paymentid,
                    travelers_count,
                    agent_id
                )
                VALUES (
                    %s,
                    CURRENT_DATE,
                    %s,
                    %s,
                    %s,
                    NULL,
                    %s,
                    %s,
                    NULL
                );
            """, (
                new_booking_id,
                booking_status,
                flight["flightid"],
                self.customer_id,
                new_payment_id,
                travelers_count
            ))

            conn.commit()

            cursor.close()
            conn.close()

            messagebox.showinfo(
                "Flight Booking Created",
                f"Flight booking #{new_booking_id} was created successfully.\n\n"
                f"A new payment #{new_payment_id} was created for ${total_amount}.\n\n"
                "The booking was created without a package and without an assigned agent."
            )

            self.load_customer_bookings()

        except Exception as e:
            conn.rollback()
            conn.close()

            messagebox.showerror(
                "Booking Error",
                f"Failed to create flight booking:\n{e}"
            )

    # ------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------

    def switch_to_admin(self):
        self.destroy()

        if self.on_switch_to_admin:
            self.on_switch_to_admin()