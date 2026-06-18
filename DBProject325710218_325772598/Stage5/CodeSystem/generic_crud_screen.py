import customtkinter as ctk
from tkinter import ttk, messagebox
from psycopg2 import sql
from database import get_db_connection


class GenericCrudScreen(ctk.CTkToplevel):
    def __init__(self, parent, table_name):
        super().__init__(parent)

        self.table_name = table_name
        self.columns_info = []
        self.columns = []
        self.primary_key = None
        self.row_map = {}

        self.title(f"SkyBound - {self.format_table_title(table_name)}")
        self.geometry("1100x720")
        self.resizable(False, False)
        self.configure(fg_color="#FFFFFF")
        self.grab_set()

        self.load_table_metadata()
        self.build_screen()
        self.load_data()

    def format_table_title(self, table_name):
        return table_name.replace("_", " ").title()

    def format_column_title(self, column_name):
        lower = column_name.lower()
        current_table = self.table_name.lower()

        # בדיקות קבועות לטבלאות אחרות
        if lower == "aircraftid":
            return "Aircraft Type"
        if lower == "origindestinationid":
            return "Origin"
        if lower == "finaldestinationid":
            return "Final Destination"
        if lower == "flightid" or lower == "flight_id":
            return "Linked Flight Route"

        # --- הפרדה מוחלטת לפי שם הטבלה הנוכחית ---

        # א) אם אנחנו במסך חבילות נופש
        if current_table == "travelpackage":
            if lower == "hotelid" or lower == "hotel_id":
                return "Hotel & Location"  # תצוגה נקייה ללא המילה ID עבור החבילות

        # ב) אם אנחנו במסך המלונות עצמו
        if current_table == "hotels":
            if lower == "hotelid" or lower == "hotel_id":
                return "Hotel ID"  # משאיר את ה-ID המקורי של המלון בעמודה הראשונה
            if lower == "destinationid" or lower == "destination_id":
                return "Location"  # כותרת חלקה ונקייה ללא סוגריים למסך המלונות

        return column_name.replace("_", " ").title()

    def load_table_metadata(self):
        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT column_name, data_type, is_nullable
                FROM information_schema.columns
                WHERE table_schema = 'public'
                  AND table_name = %s
                ORDER BY ordinal_position;
            """, (self.table_name,))

            rows = cursor.fetchall()

            self.columns_info = [
                {
                    "name": row[0],
                    "type": row[1],
                    "nullable": row[2]
                }
                for row in rows
            ]

            self.columns = [col["name"] for col in self.columns_info]

            cursor.execute("""
                SELECT kcu.column_name
                FROM information_schema.table_constraints tc
                JOIN information_schema.key_column_usage kcu
                    ON tc.constraint_name = kcu.constraint_name
                   AND tc.table_schema = kcu.table_schema
                WHERE tc.constraint_type = 'PRIMARY KEY'
                  AND tc.table_schema = 'public'
                  AND tc.table_name = %s
                ORDER BY kcu.ordinal_position;
            """, (self.table_name,))

            pk_rows = cursor.fetchall()

            if len(pk_rows) == 1:
                self.primary_key = pk_rows[0][0]
            else:
                self.primary_key = None

            cursor.close()
            conn.close()

        except Exception as e:
            self.show_modern_message(
                "Metadata Error",
                f"Failed to load table metadata:\n{e}",
                is_error=True
            )

    def build_screen(self):
        self.top_bar = ctk.CTkFrame(self, fg_color="transparent")
        self.top_bar.pack(fill="x", padx=40, pady=(25, 10))

        self.title_label = ctk.CTkLabel(
            self.top_bar,
            text=f"📋 {self.format_table_title(self.table_name)} Management",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#0F2C59"
        )
        self.title_label.pack(side="left")

        self.search_frame = ctk.CTkFrame(self.top_bar, fg_color="transparent")
        self.search_frame.pack(side="right")

        self.search_entry = ctk.CTkEntry(
            self.search_frame,
            width=240,
            height=36,
            corner_radius=8,
            placeholder_text="Search in table...",
            border_color="#CBD5E1",
            fg_color="#F8FAFC"
        )
        self.search_entry.pack(side="left", padx=(0, 8))

        self.search_btn = ctk.CTkButton(
            self.search_frame,
            text="🔍 Find & Focus",
            width=110,
            height=36,
            corner_radius=8,
            fg_color="#1F6AA5",
            hover_color="#144973",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            command=self.find_and_focus_row
        )
        self.search_btn.pack(side="left")

        self.table_container = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#E2E8F0",
            corner_radius=12
        )
        self.table_container.pack(fill="both", expand=True, padx=40, pady=(5, 5))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Modern.Treeview",
            background="#FFFFFF",
            foreground="#1E293B",
            rowheight=45,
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
            background=[("selected", "#0F2C59"), ("focus", "#0F2C59")],
            foreground=[("selected", "#FFFFFF"), ("focus", "#FFFFFF")]
        )

        self.tree = ttk.Treeview(
            self.table_container,
            columns=self.columns,
            show="headings",
            style="Modern.Treeview"
        )

        for column in self.columns:
            self.tree.heading(
                column,
                text=self.format_column_title(column),
                anchor="w"
            )

            self.tree.column(
                column,
                width=self.get_column_width(column),
                anchor="w"
            )

        self.tree.pack(fill="both", expand=True, padx=15, pady=15)
        self.tree.bind("<MouseWheel>", self.on_mouse_wheel)

        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(fill="x", padx=40, pady=(15, 25))

        self.add_btn = ctk.CTkButton(
            self.btn_frame,
            text="➕ Add New Record",
            height=40,
            corner_radius=8,
            fg_color="#10B981",
            hover_color="#059669",
            font=ctk.CTkFont(weight="bold"),
            command=self.open_add_dialog
        )
        self.add_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.update_btn = ctk.CTkButton(
            self.btn_frame,
            text="🔄 Update Selected",
            height=40,
            corner_radius=8,
            fg_color="#F59E0B",
            hover_color="#D97706",
            font=ctk.CTkFont(weight="bold"),
            command=self.open_update_dialog
        )
        self.update_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.delete_btn = ctk.CTkButton(
            self.btn_frame,
            text="❌ Delete Selected",
            height=40,
            corner_radius=8,
            fg_color="#EF4444",
            hover_color="#DC2626",
            font=ctk.CTkFont(weight="bold"),
            command=self.delete_record
        )
        self.delete_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.close_btn = ctk.CTkButton(
            self.btn_frame,
            text="Close",
            height=40,
            corner_radius=8,
            fg_color="#64748B",
            hover_color="#475569",
            font=ctk.CTkFont(weight="bold"),
            command=self.destroy
        )
        self.close_btn.pack(side="left", padx=6, expand=True, fill="x")

    def get_column_width(self, column):
        lower = column.lower()

        if column == self.primary_key:
            return 90
        if "email" in lower:
            return 220
        if "description" in lower:
            return 250
        if "name" in lower:
            return 200
        if "date" in lower:
            return 120
        if "status" in lower:
            return 130
        if "phone" in lower:
            return 140
        if "price" in lower or "amount" in lower:
            return 120
        if "destination" in lower or "origin" in lower:
            return 220
        if "aircraftid" in lower:
            return 160
        if "hotelid" in lower or "hotel_id" in lower or "flightid" in lower or "flight_id" in lower:
            return 270

        return 130

    def on_mouse_wheel(self, event):
        self.tree.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def show_modern_message(self, title, message, is_error=False):
        popup = ctk.CTkToplevel(self)
        popup.title(title)
        popup.geometry("430x230")
        popup.resizable(False, False)
        popup.configure(fg_color="#FFFFFF")
        popup.grab_set()

        popup.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() // 2) - (430 // 2)
        y = self.winfo_y() + (self.winfo_height() // 2) - (230 // 2)
        popup.geometry(f"+{x}+{y}")

        icon = "⚠️" if is_error else "✨"
        color = "#EF4444" if is_error else "#0F2C59"

        ctk.CTkLabel(
            popup,
            text=f"{icon} {title}",
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
            text_color=color
        ).pack(pady=(25, 10))

        ctk.CTkLabel(
            popup,
            text=message,
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#475569",
            wraplength=370
        ).pack(pady=10)

        ctk.CTkButton(
            popup,
            text="OK",
            width=100,
            height=32,
            corner_radius=6,
            fg_color="#1F6AA5",
            hover_color="#144973",
            font=ctk.CTkFont(weight="bold"),
            command=popup.destroy
        ).pack(pady=(10, 15))

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.row_map.clear()

        if not self.columns:
            self.show_modern_message(
                "Table Error",
                f"No columns were found for table: {self.table_name}",
                is_error=True
            )
            return

        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            if self.table_name.lower() == "flight":
                query = """
                    SELECT 
                        f.flightid,
                        f.departuredate,
                        f.departuretime,
                        f.arrivaldate,
                        f.arrivaltime,
                        CONCAT(a.aircrafttype, ' ', a.model) AS aircraft_info,
                        CONCAT(d_org.city, ', ', d_org.country) AS origin_destination,
                        CONCAT(d_dst.city, ', ', d_dst.country) AS final_destination,
                        f.airline,
                        f.return_date,
                        f.price
                    FROM public.flight f
                    LEFT JOIN public.aircraft a ON f.aircraftid = a.aircraftid
                    LEFT JOIN public.destination d_org ON f.origindestinationid = d_org.destinationid
                    LEFT JOIN public.destination d_dst ON f.finaldestinationid = d_dst.destinationid
                    ORDER BY f.flightid;
                """
                cursor.execute(query)

                # --- חפשי את הבלוק של travelpackage והוסיפי מיד מתחתיו את ה-elif עבור המלונות ---
            elif self.table_name.lower() == "hotels":
                query = """
                                SELECT 
                                    h.hotel_id,
                                    h.hotel_name,
                                    h.rating,
                                    h.price_per_night,
                                    CONCAT(d.city, ', ', d.country) AS destination_id -- מחליף את ה-ID בעיר ומדינה
                                FROM public.hotels h
                                LEFT JOIN public.destination d ON h.destination_id = d.destinationid
                                ORDER BY h.hotel_id;
                            """
                cursor.execute(query)

            elif self.table_name.lower() == "travelpackage":
                query = """
                                SELECT 
                                    tp.packageid,
                                    tp.packagename,
                                    tp.startdate,
                                    tp.enddate,
                                    tp.price,
                                    CASE 
                                        WHEN h.hotel_id IS NULL THEN 'None'
                                        ELSE CONCAT(h.hotel_name, ' (', d_hotel.city, ', ', d_hotel.country, ')')
                                    END AS hotel_id,   -- <--- שינוי מ-hotel_info לשם העמודה המקורי
                                    CASE 
                                        WHEN f.flightid IS NULL THEN 'None'
                                        ELSE CONCAT(d_flight_org.city, ' → ', d_flight_dst.city, ' | ', f.departuredate)
                                    END AS flight_id   -- <--- שינוי מ-flight_info לשם העמודה המקורי
                                FROM public.travelpackage tp
                                LEFT JOIN public.hotels h ON tp.hotel_id = h.hotel_id
                                LEFT JOIN public.destination d_hotel ON h.destination_id = d_hotel.destinationid
                                LEFT JOIN public.flight f ON tp.flight_id = f.flightid
                                LEFT JOIN public.destination d_flight_org ON f.origindestinationid = d_flight_org.destinationid
                                LEFT JOIN public.destination d_flight_dst ON f.finaldestinationid = d_flight_dst.destinationid
                                ORDER BY tp.packageid;
                            """
                cursor.execute(query)


            else:
                order_column = self.primary_key if self.primary_key else self.columns[0]
                query = sql.SQL("SELECT {} FROM {} ORDER BY {};").format(
                    sql.SQL(", ").join(sql.Identifier(col) for col in self.columns),
                    sql.Identifier("public", self.table_name),
                    sql.Identifier(order_column)
                )
                cursor.execute(query)

            rows = cursor.fetchall()

            for index, row in enumerate(rows):
                tag = "even" if index % 2 == 0 else "odd"
                clean_row = tuple("None" if value is None else value for value in row)

                item_id = self.tree.insert(
                    "",
                    "end",
                    values=clean_row,
                    tags=(tag,)
                )

                self.row_map[item_id] = [str(value).strip().lower() for value in clean_row]

            self.tree.tag_configure("even", background="#FFFFFF")
            self.tree.tag_configure("odd", background="#F8FAFC")

            cursor.close()
            conn.close()

        except Exception as e:
            self.show_modern_message(
                "Database Error",
                f"Failed to load records:\n{e}",
                is_error=True
            )

    def find_and_focus_row(self):
        search_query = self.search_entry.get().strip().lower()

        if not search_query:
            self.show_modern_message(
                "Search Empty",
                "Please type a value to search.",
                is_error=True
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
            self.show_modern_message(
                "Not Found",
                f"No row contains: '{self.search_entry.get()}'",
                is_error=True
            )

    def can_auto_generate_primary_key(self):
        if not self.primary_key:
            return False

        pk_info = next(
            (col for col in self.columns_info if col["name"] == self.primary_key),
            None
        )

        if not pk_info:
            return False

        return pk_info["type"] in ["integer", "bigint", "smallint", "numeric"]

    def generate_next_primary_key(self):
        if not self.can_auto_generate_primary_key():
            return None

        conn = get_db_connection()
        if not conn:
            return None

        try:
            cursor = conn.cursor()

            query = sql.SQL("SELECT COALESCE(MAX({}), 0) + 1 FROM {};").format(
                sql.Identifier(self.primary_key),
                sql.Identifier("public", self.table_name)
            )

            cursor.execute(query)
            next_id = cursor.fetchone()[0]

            cursor.close()
            conn.close()

            return next_id

        except Exception as e:
            print(f"Error generating primary key: {e}")
            return None

    def get_editable_columns_for_add(self):
        if self.can_auto_generate_primary_key():
            return [col for col in self.columns if col != self.primary_key]

        return self.columns

    def get_editable_columns_for_update(self):
        if self.primary_key:
            return [col for col in self.columns if col != self.primary_key]

        return self.columns

    def open_add_dialog(self):
        generated_id = self.generate_next_primary_key()
        editable_columns = self.get_editable_columns_for_add()

        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Add New {self.format_table_title(self.table_name)} Record")
        dialog.geometry("500x650")
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text=f"➕ Create {self.format_table_title(self.table_name)} Record",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#0F2C59"
        ).pack(pady=(12, 2))

        if generated_id is not None:
            ctk.CTkLabel(
                dialog,
                text=f"Assigned {self.format_column_title(self.primary_key)}: {generated_id}",
                font=ctk.CTkFont(size=13, weight="bold"),
                text_color="#10B981"
            ).pack(pady=(0, 5))

        form_frame = ctk.CTkScrollableFrame(
            dialog,
            fg_color="#FFFFFF",
            width=420,
            height=480
        )
        form_frame.pack(fill="both", expand=True, padx=35, pady=(5, 5))

        entries = {}

        for column in editable_columns:
            column_info = next(
                (col for col in self.columns_info if col["name"] == column),
                None
            )

            nullable_text = "Optional" if column_info and column_info["nullable"] == "YES" else "Required"

            f = ctk.CTkFrame(form_frame, fg_color="transparent")
            f.pack(fill="x", padx=5, pady=3)

            ctk.CTkLabel(
                f,
                text=f"{self.format_column_title(column)} ({nullable_text})",
                font=ctk.CTkFont(size=11, weight="bold"),
                text_color="#64748B"
            ).pack(anchor="w")

            entries[column] = ctk.CTkEntry(
                f,
                height=28,
                corner_radius=6,
                border_color="#CBD5E1"
            )
            entries[column].pack(fill="x")

        def save_new():
            conn_ins = get_db_connection()
            if not conn_ins:
                return

            try:
                insert_columns = list(editable_columns)
                values = [
                    entries[column].get().strip() or None
                    for column in editable_columns
                ]

                if generated_id is not None:
                    insert_columns = [self.primary_key] + insert_columns
                    values = [generated_id] + values

                query = sql.SQL("INSERT INTO {} ({}) VALUES ({});").format(
                    sql.Identifier("public", self.table_name),
                    sql.SQL(", ").join(sql.Identifier(col) for col in insert_columns),
                    sql.SQL(", ").join(sql.Placeholder() for _ in insert_columns)
                )

                cursor = conn_ins.cursor()
                cursor.execute(query, values)
                conn_ins.commit()

                cursor.close()
                conn_ins.close()

                dialog.destroy()
                self.load_data()
                self.show_modern_message(
                    "Success",
                    "New record added successfully."
                )

            except Exception as ex:
                self.show_modern_message(
                    "SQL Error",
                    f"Failed to add record:\n{ex}",
                    is_error=True
                )

        ctk.CTkButton(
            dialog,
            text="Save Record",
            fg_color="#10B981",
            hover_color="#059669",
            font=ctk.CTkFont(weight="bold"),
            command=save_new
        ).pack(pady=15, padx=40, fill="x")

    def open_update_dialog(self):
        selected = self.tree.selection()

        if not selected:
            self.show_modern_message(
                "Selection Missing",
                "Please select a row from the table to update.",
                is_error=True
            )
            return

        if not self.primary_key:
            self.show_modern_message(
                "Update Blocked",
                "This generic screen can update only tables with one primary key.",
                is_error=True
            )
            return

        selected_values = self.tree.item(selected[0], "values")
        pk_index = self.columns.index(self.primary_key)
        pk_value = selected_values[pk_index]

        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            query = sql.SQL("SELECT {} FROM {} WHERE {} = %s;").format(
                sql.SQL(", ").join(sql.Identifier(col) for col in self.columns),
                sql.Identifier("public", self.table_name),
                sql.Identifier(self.primary_key)
            )

            cursor.execute(query, (pk_value,))
            current_data = cursor.fetchone()

            cursor.close()
            conn.close()

        except Exception as e:
            self.show_modern_message(
                "Database Error",
                f"Failed to load selected record:\n{e}",
                is_error=True
            )
            return

        if not current_data:
            self.show_modern_message(
                "Not Found",
                f"No record found with {self.primary_key}: {pk_value}",
                is_error=True
            )
            return

        editable_columns = self.get_editable_columns_for_update()

        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Update {self.format_table_title(self.table_name)} Record")
        dialog.geometry("500x650")
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text=f"🔄 Edit Record #{pk_value}",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#0F2C59"
        ).pack(pady=(12, 2))

        ctk.CTkLabel(
            dialog,
            text=f"{self.format_column_title(self.primary_key)} cannot be changed",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#64748B"
        ).pack(pady=(0, 5))

        form_frame = ctk.CTkScrollableFrame(
            dialog,
            fg_color="#FFFFFF",
            width=420,
            height=480
        )
        form_frame.pack(fill="both", expand=True, padx=35, pady=(5, 5))

        entries = {}

        for column in editable_columns:
            index = self.columns.index(column)
            value = current_data[index]

            f = ctk.CTkFrame(form_frame, fg_color="transparent")
            f.pack(fill="x", padx=5, pady=3)

            ctk.CTkLabel(
                f,
                text=self.format_column_title(column),
                font=ctk.CTkFont(size=11, weight="bold"),
                text_color="#64748B"
            ).pack(anchor="w")

            entries[column] = ctk.CTkEntry(
                f,
                height=28,
                corner_radius=6,
                border_color="#CBD5E1"
            )
            entries[column].pack(fill="x")

            entries[column].insert(0, "" if value is None else str(value))

        def save_update():
            conn_upd = get_db_connection()
            if not conn_upd:
                return

            try:
                values = [
                    entries[column].get().strip() or None
                    for column in editable_columns
                ]
                values.append(pk_value)

                set_clause = sql.SQL(", ").join(
                    sql.SQL("{} = %s").format(sql.Identifier(column))
                    for column in editable_columns
                )

                query = sql.SQL("UPDATE {} SET {} WHERE {} = %s;").format(
                    sql.Identifier("public", self.table_name),
                    set_clause,
                    sql.Identifier(self.primary_key)
                )

                cursor = conn_upd.cursor()
                cursor.execute(query, values)
                conn_upd.commit()

                cursor.close()
                conn_upd.close()

                dialog.destroy()
                self.load_data()
                self.show_modern_message(
                    "Success",
                    "Record updated successfully."
                )

            except Exception as ex:
                self.show_modern_message(
                    "SQL Error",
                    f"Failed to update record:\n{ex}",
                    is_error=True
                )

        ctk.CTkButton(
            dialog,
            text="Save Changes",
            fg_color="#F59E0B",
            hover_color="#D97706",
            font=ctk.CTkFont(weight="bold"),
            command=save_update
        ).pack(pady=15, padx=40, fill="x")

    def get_foreign_key_references_to_this_table(self):
        if not self.primary_key:
            return []

        conn = get_db_connection()
        if not conn:
            return []

        try:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    kcu.table_schema,
                    kcu.table_name,
                    kcu.column_name
                FROM information_schema.table_constraints tc
                JOIN information_schema.key_column_usage kcu
                    ON tc.constraint_name = kcu.constraint_name
                   AND tc.table_schema = kcu.table_schema
                JOIN information_schema.constraint_column_usage ccu
                    ON ccu.constraint_name = tc.constraint_name
                   AND ccu.constraint_schema = tc.constraint_schema
                WHERE tc.constraint_type = 'FOREIGN KEY'
                  AND ccu.table_schema = 'public'
                  AND ccu.table_name = %s
                  AND ccu.column_name = %s;
            """, (self.table_name, self.primary_key))

            references = cursor.fetchall()

            cursor.close()
            conn.close()

            return references

        except Exception as e:
            print(f"Error reading foreign key references: {e}")
            return []

    def check_if_record_is_referenced(self, pk_value):
        references = self.get_foreign_key_references_to_this_table()
        blocking_references = []

        conn = get_db_connection()
        if not conn:
            return ["Database connection failed"]

        try:
            cursor = conn.cursor()

            for schema_name, ref_table, ref_column in references:
                query = sql.SQL("SELECT COUNT(*) FROM {} WHERE {} = %s;").format(
                    sql.Identifier(schema_name, ref_table),
                    sql.Identifier(ref_column)
                )

                cursor.execute(query, (pk_value,))
                count = cursor.fetchone()[0]

                if count > 0:
                    blocking_references.append(
                        f"{count} row(s) in table '{ref_table}', column '{ref_column}'"
                    )

            cursor.close()
            conn.close()

            return blocking_references

        except Exception as e:
            return [f"Could not check references: {e}"]

    def delete_record(self):
        selected = self.tree.selection()

        if not selected:
            self.show_modern_message(
                "Selection Missing",
                "Please select a row from the table to delete.",
                is_error=True
            )
            return

        if not self.primary_key:
            self.show_modern_message(
                "Delete Blocked",
                "This generic screen can delete only tables with one primary key.",
                is_error=True
            )
            return

        selected_values = self.tree.item(selected[0], "values")
        pk_index = self.columns.index(self.primary_key)
        pk_value = selected_values[pk_index]

        blocking_references = self.check_if_record_is_referenced(pk_value)

        if blocking_references:
            message = (
                f"Cannot delete this record.\n\n"
                f"{self.format_column_title(self.primary_key)}: {pk_value}\n\n"
                f"This record is referenced by:\n"
                + "\n".join(f"• {item}" for item in blocking_references)
                + "\n\nPlease delete or update the dependent records first."
            )

            self.show_modern_message(
                "Integrity Block",
                message,
                is_error=True
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete this record?\n\n"
            f"{self.format_column_title(self.primary_key)}: {pk_value}"
        )

        if not confirm:
            return

        conn = get_db_connection()
        if not conn:
            return

        try:
            cursor = conn.cursor()

            query = sql.SQL("DELETE FROM {} WHERE {} = %s;").format(
                sql.Identifier("public", self.table_name),
                sql.Identifier(self.primary_key)
            )

            cursor.execute(query, (pk_value,))
            conn.commit()

            cursor.close()
            conn.close()

            self.load_data()
            self.show_modern_message(
                "Success",
                "Record deleted successfully."
            )

        except Exception as e:
            self.show_modern_message(
                "Database Error",
                f"An error occurred during deletion:\n{e}",
                is_error=True
            )