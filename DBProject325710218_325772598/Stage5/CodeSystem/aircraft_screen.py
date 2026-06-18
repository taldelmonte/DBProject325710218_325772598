import customtkinter as ctk
from tkinter import ttk
from database import get_db_connection

class AircraftScreen(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("SkyBound - Aircraft Fleet")
        self.geometry("1100x720")
        self.resizable(False, False)
        self.configure(fg_color="#FFFFFF")

        self.grab_set()

        # שמירת מזהי השורות בזיכרון לצורך החיפוש
        self.row_map = {}

        # --- Topbar: כותרת + שורת חיפוש קומפקטית ---
        self.top_bar = ctk.CTkFrame(self, fg_color="transparent")
        self.top_bar.pack(fill="x", padx=40, pady=(25, 10))

        self.title_label = ctk.CTkLabel(
            self.top_bar,
            text="✈️ Aircraft Fleet Management",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#0F2C59"
        )
        self.title_label.pack(side="left")

        # קבוצת החיפוש
        self.search_frame = ctk.CTkFrame(self.top_bar, fg_color="transparent")
        self.search_frame.pack(side="right")

        self.search_entry = ctk.CTkEntry(
            self.search_frame,
            width=240,
            height=36,
            corner_radius=8,
            placeholder_text="Enter exact ID, Type or Model...",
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
            text_color="#FFFFFF",
            fg_color="#1F6AA5",
            hover_color="#144973",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            command=self.find_and_focus_aircraft
        )
        self.search_btn.pack(side="left")

        # --- מרכז המסך: מכולת הטבלה המתוחה למטה לחלוטין ---
        self.table_container = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            border_width=1,
            border_color="#E2E8F0",
            corner_radius=12
        )
        self.table_container.pack(fill="both", expand=True, padx=40, pady=(5, 5))

        # הגדרת עיצוב הטבלה
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Aircraft.Treeview",
            background="#FFFFFF",
            foreground="#1E293B",
            rowheight=45,
            fieldbackground="#FFFFFF",
            font=("Segoe UI", 11),
            borderwidth=0
        )
        style.configure(
            "Aircraft.Treeview.Heading",
            background="#F1F5F9",
            foreground="#475569",
            font=("Segoe UI", 11, "bold"),
            rowheight=40,
            borderwidth=0
        )
        style.map("Aircraft.Treeview",
                  background=[('selected', '#0F2C59'), ('focus', '#0F2C59')],
                  foreground=[('selected', '#FFFFFF'), ('focus', '#FFFFFF')])

        columns = ("id", "seat_count", "type", "year", "model")
        self.tree = ttk.Treeview(self.table_container, columns=columns, show="headings", style="Aircraft.Treeview")

        # יישור אחיד ומדויק של כל הכותרות לשמאל (w)
        self.tree.heading("id", text="Aircraft ID", anchor="w")
        self.tree.heading("seat_count", text="Seat Count", anchor="w")
        self.tree.heading("type", text="Aircraft Type", anchor="w")
        self.tree.heading("year", text="Manufacture Year", anchor="w")
        self.tree.heading("model", text="Model", anchor="w")

        # התאמת יישור השורות הפנימיות שיהיה זהה לחלוטין לכותרות
        self.tree.column("id", width=100, anchor="w")
        self.tree.column("seat_count", width=140, anchor="w")
        self.tree.column("type", width=180, anchor="w")
        self.tree.column("year", width=160, anchor="w")
        self.tree.column("model", width=180, anchor="w")

        self.tree.pack(side="left", fill="both", expand=True, padx=(15, 0), pady=15)

        scrollbar = ctk.CTkScrollbar(
            self.table_container,
            orientation="vertical",
            command=self.tree.yview,
            fg_color="transparent",
            button_color="#CBD5E1",
            button_hover_color="#1F6AA5",
            width=10
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y", padx=15, pady=15)

        # הפעלת גלילת עכבר
        self.tree.bind("<MouseWheel>", self.on_mouse_wheel)

        # --- תחתית המסך: כפתורי CRUD מערכתיים ---
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(fill="x", padx=40, pady=(15, 25))

        self.add_btn = ctk.CTkButton(self.btn_frame, text="➕ Add New Aircraft", height=40, corner_radius=8,
                                     fg_color="#10B981", hover_color="#059669", font=ctk.CTkFont(weight="bold"),
                                     command=self.open_add_dialog)
        self.add_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.update_btn = ctk.CTkButton(self.btn_frame, text="🔄 Update Selected", height=40, corner_radius=8,
                                        fg_color="#F59E0B", hover_color="#D97706", font=ctk.CTkFont(weight="bold"),
                                        command=self.open_update_dialog)
        self.update_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.delete_btn = ctk.CTkButton(self.btn_frame, text="❌ Delete Selected", height=40, corner_radius=8,
                                        fg_color="#EF4444", hover_color="#DC2626", font=ctk.CTkFont(weight="bold"),
                                        command=self.delete_aircraft)
        self.delete_btn.pack(side="left", padx=6, expand=True, fill="x")

        # --- הוסיפי את כפתור הסגירה מיד מתחת ל-self.delete_btn.pack ---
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

        # טעינת הנתונים
        self.load_data()

    def on_mouse_wheel(self, event):
        self.tree.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def show_modern_message(self, title, message, is_error=False):
        popup = ctk.CTkToplevel(self)
        popup.title(title)
        popup.geometry("420x220")
        popup.resizable(False, False)
        popup.configure(fg_color="#FFFFFF")
        popup.grab_set()

        popup.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() // 2) - (420 // 2)
        y = self.winfo_y() + (self.winfo_height() // 2) - (220 // 2)
        popup.geometry(f"+{x}+{y}")

        icon = "⚠️" if is_error else "✨"
        color = "#EF4444" if is_error else "#0F2C59"

        ctk.CTkLabel(popup, text=f"{icon} {title}", font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold"),
                     text_color=color).pack(pady=(25, 10))
        ctk.CTkLabel(popup, text=message, font=ctk.CTkFont(family="Segoe UI", size=12), text_color="#475569",
                     wraplength=360).pack(pady=10)

        btn = ctk.CTkButton(popup, text="OK", width=100, height=32, corner_radius=6, fg_color="#1F6AA5",
                            hover_color="#144973", font=ctk.CTkFont(weight="bold"), command=popup.destroy)
        btn.pack(pady=(10, 15))

    # --- Database Operations ---

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.row_map.clear()

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT aircraftid, seatcount, aircrafttype, manufactureyear, model FROM public.aircraft ORDER BY aircraftid;")
                rows = cursor.fetchall()

                for index, row in enumerate(rows):
                    tag = "even" if index % 2 == 0 else "odd"
                    item_id = self.tree.insert("", "end", values=row, tags=(tag,))

                    self.row_map[item_id] = {
                        "id": str(row[0]).strip().lower(),
                        "type": str(row[2]).strip().lower(),
                        "model": str(row[4]).strip().lower()
                    }

                self.tree.tag_configure("even", background="#FFFFFF")
                self.tree.tag_configure("odd", background="#F8FAFC")

                cursor.close()
                conn.close()
            except Exception as e:
                self.show_modern_message("Database Error", f"Failed to load aircraft fleet:\n{e}", is_error=True)

    # --- תיקון מנגנון החיפוש: התאמה מדויקת בלבד ומניעת קפיצות שווא ---
    def find_and_focus_aircraft(self):
        search_query = self.search_entry.get().strip().lower()
        if not search_query:
            self.show_modern_message("Search Empty", "Please type an Aircraft ID, Type or Model.", is_error=True)
            return

        found_item = None
        for item_id, info in self.row_map.items():
            # שימוש ב-== (התאמה מלאה) עבור מזהה המטוס כדי למנוע מ-1 לקפוץ ל-5, וחיפוש קפדני בשאר הערכים
            if search_query == info["id"] or search_query == info["type"] or search_query == info["model"]:
                found_item = item_id
                break

        if found_item:
            self.tree.selection_clear()
            self.tree.selection_set(found_item)
            self.tree.focus(found_item)
            self.tree.see(found_item)
        else:
            # אם לא נמצא רכיב מדויק, ננקה בחירות קודמות ונקפיץ הודעת שגיאה מסודרת ומודרנית
            self.tree.selection_clear()
            self.show_modern_message("Not Found", f"No aircraft found with exact ID, Type or Model matching: '{self.search_entry.get()}'", is_error=True)

    def open_add_dialog(self):
        next_id = 501
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT MAX(aircraftid) FROM public.aircraft;")
                max_id = cursor.fetchone()[0]
                if max_id and max_id >= 501:
                    next_id = max_id + 1
                cursor.close()
                conn.close()
            except Exception as e:
                print(f"Error generating ID: {e}")

        dialog = ctk.CTkToplevel(self)
        dialog.title("Add New Aircraft")
        dialog.geometry("450x550")
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(dialog, text="➕ Register Fleet Aircraft", font=ctk.CTkFont(size=18, weight="bold"), text_color="#0F2C59").pack(pady=(12, 2))
        ctk.CTkLabel(dialog, text=f"Assigned Aircraft ID: {next_id}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#10B981").pack(pady=(0, 5))

        entries = {}
        fields = [
            ("Seat Count", "seats"),
            ("Aircraft Type (e.g., Boeing, Airbus)", "type"),
            ("Manufacture Year", "year"),
            ("Model Name/Number", "model")
        ]

        for label_text, key in fields:
            f = ctk.CTkFrame(dialog, fg_color="transparent")
            f.pack(fill="x", padx=40, pady=2)
            ctk.CTkLabel(f, text=label_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748B").pack(anchor="w")
            entries[key] = ctk.CTkEntry(f, height=28, corner_radius=6, border_color="#CBD5E1")
            entries[key].pack(fill="x")

        def save_new():
            conn_ins = get_db_connection()
            if conn_ins:
                try:
                    cursor = conn_ins.cursor()
                    cursor.execute(
                        "INSERT INTO public.aircraft (aircraftid, seatcount, aircrafttype, manufactureyear, model) VALUES (%s, %s, %s, %s, %s);",
                        (next_id, int(entries["seats"].get().strip()) if entries["seats"].get().strip() else None,
                         entries["type"].get().strip() or None,
                         int(entries["year"].get().strip()) if entries["year"].get().strip() else None,
                         entries["model"].get().strip() or None)
                    )
                    conn_ins.commit()
                    cursor.close()
                    conn_ins.close()
                    dialog.destroy()
                    self.load_data()
                    self.show_modern_message("Success", "New aircraft added to fleet successfully!")
                except Exception as ex:
                    self.show_modern_message("SQL Error", f"Failed to save aircraft:\n{ex}", is_error=True)

        ctk.CTkButton(dialog, text="Save Aircraft", fg_color="#10B981", hover_color="#059669", font=ctk.CTkFont(weight="bold"), command=save_new).pack(pady=15, padx=40, fill="x")

    def open_update_dialog(self):
        selected = self.tree.selection()
        search_id = self.search_entry.get().strip()

        aircraft_id = None
        if selected:
            aircraft_id = self.tree.item(selected[0], "values")[0]
        elif search_id.isdigit():
            aircraft_id = search_id

        if not aircraft_id:
            self.show_modern_message("Action Required", "Please select a row from the table or type a valid Aircraft ID in the search box first.", is_error=True)
            return

        conn = get_db_connection()
        current_data = None
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT seatcount, aircrafttype, manufactureyear, model FROM public.aircraft WHERE aircraftid = %s;", (aircraft_id,))
                current_data = cursor.fetchone()
                cursor.close()
                conn.close()
            except Exception as e:
                print(e)

        if not current_data:
            self.show_modern_message("Not Found", f"No aircraft found with ID: {aircraft_id}", is_error=True)
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Update Aircraft #{aircraft_id}")
        dialog.geometry("450x550")
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(dialog, text=f"🔄 Edit Aircraft Data #{aircraft_id}", font=ctk.CTkFont(size=18, weight="bold"), text_color="#0F2C59").pack(pady=15)

        entries = {}
        fields = [
            ("Seat Count", "seats"),
            ("Aircraft Type", "type"),
            ("Manufacture Year", "year"),
            ("Model", "model")
        ]

        for index, (label_text, key) in enumerate(fields):
            f = ctk.CTkFrame(dialog, fg_color="transparent")
            f.pack(fill="x", padx=40, pady=2)
            ctk.CTkLabel(f, text=label_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748B").pack(anchor="w")
            entries[key] = ctk.CTkEntry(f, height=28, corner_radius=6, border_color="#CBD5E1")
            entries[key].pack(fill="x")
            val = current_data[index]
            entries[key].insert(0, str(val) if val and val != "None" else "")

        def save_update():
            conn_upd = get_db_connection()
            if conn_upd:
                try:
                    cursor = conn_upd.cursor()
                    cursor.execute(
                        "UPDATE public.aircraft SET seatcount=%s, aircrafttype=%s, manufactureyear=%s, model=%s WHERE aircraftid=%s;",
                        (int(entries["seats"].get().strip()) if entries["seats"].get().strip() else None,
                         entries["type"].get().strip() or None,
                         int(entries["year"].get().strip()) if entries["year"].get().strip() else None,
                         entries["model"].get().strip() or None, aircraft_id)
                    )
                    conn_upd.commit()
                    cursor.close()
                    conn_upd.close()
                    dialog.destroy()
                    self.load_data()
                    self.show_modern_message("Success", "Aircraft data updated successfully!")
                except Exception as ex:
                    self.show_modern_message("SQL Error", f"Failed to save changes:\n{ex}", is_error=True)

        ctk.CTkButton(dialog, text="Save Changes", fg_color="#F59E0B", hover_color="#D97706", font=ctk.CTkFont(weight="bold"), command=save_update).pack(pady=15, padx=40, fill="x")

    def delete_aircraft(self):
        selected = self.tree.selection()
        if not selected:
            self.show_modern_message("Selection Missing", "Please select an aircraft row from the table to delete.", is_error=True)
            return

        aircraft_id = self.tree.item(selected[0], "values")[0]

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()

                cursor.execute("SELECT COUNT(*) FROM public.flight WHERE aircraftid = %s;", (aircraft_id,))
                flight_count = cursor.fetchone()[0]

                if flight_count > 0:
                    cursor.close()
                    conn.close()
                    self.show_modern_message(
                        "Integrity Block",
                        f"Cannot delete Aircraft #{aircraft_id}.\nThis aircraft is assigned to {flight_count} scheduled flight(s).\n\nPlease update or cancel the related flights first.",
                        is_error=True
                    )
                    return

                cursor.execute("DELETE FROM public.aircraft WHERE aircraftid = %s;", (aircraft_id,))
                conn.commit()
                cursor.close()
                conn.close()

                self.load_data()
                self.show_modern_message("Success", f"Aircraft #{aircraft_id} removed from fleet successfully.")
            except Exception as e:
                self.show_modern_message("Database Error", f"An error occurred during deletion:\n{e}", is_error=True)