import customtkinter as ctk
from tkinter import ttk, messagebox
from database import get_db_connection


class RelationshipScreen(ctk.CTkToplevel):
    def __init__(self, parent, table_name):
        super().__init__(parent)

        self.table_name = table_name
        self.row_map = {}

        if table_name == "partof":
            self.screen_title = "Package Destinations"
            self.columns = ("package", "destination")

        elif table_name == "operates":
            self.screen_title = "Flight Operations"
            self.columns = ("pilot", "flight")

        else:
            self.screen_title = "Relationship Table"
            self.columns = ("first", "second")

        self.title(f"SkyBound - {self.screen_title}")
        self.geometry("1100x700")
        self.resizable(False, False)
        self.configure(fg_color="#FFFFFF")
        self.grab_set()

        self.build_screen()
        self.load_data()

    def build_screen(self):
        title_label = ctk.CTkLabel(
            self,
            text=f"🔗 {self.screen_title}",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#0F2C59"
        )
        title_label.pack(pady=(25, 10))

        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.pack(fill="x", padx=40, pady=(0, 10))

        self.search_entry = ctk.CTkEntry(
            search_frame,
            width=330,
            height=36,
            corner_radius=8,
            placeholder_text="Search relationship...",
            border_color="#CBD5E1",
            fg_color="#F8FAFC"
        )
        self.search_entry.pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            search_frame,
            text="🔍 Search",
            width=110,
            height=36,
            corner_radius=8,
            fg_color="#1F6AA5",
            hover_color="#144973",
            font=ctk.CTkFont(weight="bold"),
            command=self.find_and_focus_row
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            search_frame,
            text="Clear",
            width=90,
            height=36,
            corner_radius=8,
            fg_color="#64748B",
            hover_color="#475569",
            font=ctk.CTkFont(weight="bold"),
            command=self.clear_search
        ).pack(side="left")

        table_container = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#E2E8F0",
            corner_radius=12
        )
        table_container.pack(fill="both", expand=True, padx=40, pady=10)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Modern.Treeview",
            background="#FFFFFF",
            foreground="#1E293B",
            rowheight=42,
            fieldbackground="#FFFFFF",
            font=("Segoe UI", 11),
            borderwidth=0
        )

        style.configure(
            "Modern.Treeview.Heading",
            background="#F1F5F9",
            foreground="#475569",
            font=("Segoe UI", 11, "bold"),
            rowheight=40,
            borderwidth=0
        )

        style.map(
            "Modern.Treeview",
            background=[("selected", "#0F2C59")],
            foreground=[("selected", "#FFFFFF")]
        )

        self.tree = ttk.Treeview(
            table_container,
            columns=self.columns,
            show="headings",
            style="Modern.Treeview"
        )

        scrollbar = ttk.Scrollbar(
            table_container,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        if self.table_name == "partof":
            self.tree.heading("package", text="Package", anchor="w")
            self.tree.heading("destination", text="Destination", anchor="w")

            self.tree.column("package", width=560, anchor="w")
            self.tree.column("destination", width=420, anchor="w")

        elif self.table_name == "operates":
            self.tree.heading("pilot", text="Pilot", anchor="w")
            self.tree.heading("flight", text="Flight", anchor="w")

            self.tree.column("pilot", width=380, anchor="w")
            self.tree.column("flight", width=600, anchor="w")

        else:
            self.tree.heading("first", text="First Value", anchor="w")
            self.tree.heading("second", text="Second Value", anchor="w")

            self.tree.column("first", width=450, anchor="w")
            self.tree.column("second", width=450, anchor="w")

        self.tree.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(15, 0),
            pady=15
        )

        scrollbar.pack(
            side="right",
            fill="y",
            padx=(0, 15),
            pady=15
        )

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(fill="x", padx=40, pady=(10, 25))

        ctk.CTkButton(
            btn_frame,
            text="Close",
            height=40,
            width=160,
            fg_color="#64748B",
            hover_color="#475569",
            font=ctk.CTkFont(weight="bold"),
            command=self.destroy
        ).pack(side="right", padx=6)

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.row_map.clear()

        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            if self.table_name == "partof":
                self.load_partof_data(cursor)

            elif self.table_name == "operates":
                self.load_operates_data(cursor)

            else:
                messagebox.showerror(
                    "Table Error",
                    f"Unsupported relationship table: {self.table_name}"
                )

            self.tree.tag_configure("even", background="#FFFFFF")
            self.tree.tag_configure("odd", background="#F8FAFC")

            cursor.close()
            conn.close()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Failed to load relationship data:\n{e}"
            )

    def load_partof_data(self, cursor):
        cursor.execute("""
            SELECT
                po.packageid,
                po.destinationid,

                CONCAT(
                    COALESCE(tp.packagename, 'None'),
                    ' | ',
                    COALESCE(tp.startdate::text, 'None'),
                    ' - ',
                    COALESCE(tp.enddate::text, 'None'),
                    ' | $',
                    COALESCE(tp.price::text, 'None')
                ) AS package_text,

                CONCAT(
                    COALESCE(d.city, 'None'),
                    ', ',
                    COALESCE(d.country, 'None')
                ) AS destination_text

            FROM public.partof po
            LEFT JOIN public.travelpackage tp
                ON po.packageid = tp.packageid
            LEFT JOIN public.destination d
                ON po.destinationid = d.destinationid
            ORDER BY package_text, destination_text;
        """)

        rows = cursor.fetchall()

        print(f"Loaded {len(rows)} rows from partof table")

        for index, row in enumerate(rows):
            package_id, destination_id, package_text, destination_text = row
            tag = "even" if index % 2 == 0 else "odd"

            self.insert_relationship_row(
                values=(package_text, destination_text),
                tag=tag
            )

    def load_operates_data(self, cursor):
        pilot_map = self.fetch_pilot_map(cursor)
        flight_map = self.fetch_flight_map(cursor)

        cursor.execute("SELECT * FROM public.operates ORDER BY 1, 2;")
        rows = cursor.fetchall()

        print(f"Loaded {len(rows)} rows from operates table")

        operates_columns = [desc[0] for desc in cursor.description]

        pilot_column = self.find_column(
            operates_columns,
            ["pilotid", "pilot_id", "pilot"]
        )

        flight_column = self.find_column(
            operates_columns,
            ["flightid", "flight_id", "flight"]
        )

        if not pilot_column or not flight_column:
            raise Exception(
                "Could not identify pilot and flight columns in operates table."
            )

        pilot_index = operates_columns.index(pilot_column)
        flight_index = operates_columns.index(flight_column)

        for index, row in enumerate(rows):
            pilot_id = row[pilot_index]
            flight_id = row[flight_index]

            pilot_text = pilot_map.get(pilot_id, f"Pilot {pilot_id}")
            flight_text = flight_map.get(flight_id, f"Flight {flight_id}")

            tag = "even" if index % 2 == 0 else "odd"

            self.insert_relationship_row(
                values=(pilot_text, flight_text),
                tag=tag
            )

    def fetch_pilot_map(self, cursor):
        cursor.execute("SELECT * FROM public.pilot ORDER BY 1;")

        rows = cursor.fetchall()
        pilot_columns = [desc[0] for desc in cursor.description]

        pilot_id_column = self.find_column(
            pilot_columns,
            ["pilotid", "pilot_id", "id"]
        )

        if not pilot_id_column:
            raise Exception("Could not identify primary key column in pilot table.")

        pilot_map = {}

        for row in rows:
            pilot_dict = dict(zip(pilot_columns, row))
            pilot_id = pilot_dict[pilot_id_column]
            pilot_map[pilot_id] = self.build_pilot_text(pilot_dict)

        return pilot_map

    def build_pilot_text(self, pilot_dict):
        pilot_id = self.get_value_from_options(
            pilot_dict,
            ["pilotid", "pilot_id", "id"]
        )

        full_name = self.get_value_from_options(
            pilot_dict,
            ["fullname", "full_name", "name", "pilotname", "pilot_name"]
        )

        if not full_name:
            first_name = self.get_value_from_options(
                pilot_dict,
                ["firstname", "first_name"]
            )

            last_name = self.get_value_from_options(
                pilot_dict,
                ["lastname", "last_name"]
            )

            if first_name or last_name:
                full_name = f"{first_name or ''} {last_name or ''}".strip()

        if not full_name:
            full_name = f"Pilot {pilot_id}"

        details = []

        status = self.get_value_from_options(
            pilot_dict,
            ["status", "pilotstatus", "pilot_status"]
        )

        if status:
            details.append(str(status))

        experience = self.get_value_from_options(
            pilot_dict,
            ["experienceyears", "experience_years", "experience", "years"]
        )

        if experience:
            details.append(f"{experience} years")

        license_number = self.get_value_from_options(
            pilot_dict,
            ["licensenumber", "license_number", "license"]
        )

        if license_number:
            details.append(f"License: {license_number}")

        if details:
            return f"{full_name} | " + " | ".join(details)

        return str(full_name)

    def fetch_flight_map(self, cursor):
        cursor.execute("""
            SELECT
                f.flightid,
                COALESCE(origin.city, 'None') AS origin_city,
                COALESCE(final.city, 'None') AS final_city,
                COALESCE(f.departuredate::text, 'None') AS departure_date,
                COALESCE(f.departuretime::text, '') AS departure_time,
                f.airline

            FROM public.flight f
            LEFT JOIN public.destination origin
                ON f.origindestinationid = origin.destinationid
            LEFT JOIN public.destination final
                ON f.finaldestinationid = final.destinationid
            ORDER BY f.departuredate, f.flightid;
        """)

        rows = cursor.fetchall()
        flight_map = {}

        for row in rows:
            flight_id = row[0]
            origin_city = row[1]
            final_city = row[2]
            departure_date = row[3]
            departure_time = row[4]
            airline = row[5]

            flight_text = (
                f"{origin_city} → {final_city} | "
                f"{departure_date} {departure_time}"
            )

            if airline is not None and str(airline).strip() != "":
                flight_text += f" | {airline}"

            flight_map[flight_id] = flight_text

        return flight_map

    def insert_relationship_row(self, values, tag):
        item_id = self.tree.insert(
            "",
            "end",
            values=values,
            tags=(tag,)
        )

        self.row_map[item_id] = [
            str(value).strip().lower()
            for value in values
        ]

    def find_and_focus_row(self):
        search_query = self.search_entry.get().strip().lower()

        if not search_query:
            messagebox.showwarning(
                "Search Empty",
                "Please type a value to search."
            )
            return

        found_item = None

        for item_id, values in self.row_map.items():
            for value in values:
                if search_query in value:
                    found_item = item_id
                    break

            if found_item:
                break

        if found_item:
            self.tree.selection_clear()
            self.tree.selection_set(found_item)
            self.tree.focus(found_item)
            self.tree.see(found_item)
        else:
            self.tree.selection_clear()
            messagebox.showinfo(
                "Not Found",
                f"No relationship contains: '{self.search_entry.get()}'"
            )

    def clear_search(self):
        self.search_entry.delete(0, "end")
        self.tree.selection_clear()

    def find_column(self, columns, possible_names):
        normalized_columns = {
            column.lower(): column
            for column in columns
        }

        for name in possible_names:
            if name.lower() in normalized_columns:
                return normalized_columns[name.lower()]

        return None

    def get_value_from_options(self, data_dict, possible_names):
        for name in possible_names:
            for key, value in data_dict.items():
                if key.lower() == name.lower():
                    if value is None or value == "":
                        return None
                    return value

        return None