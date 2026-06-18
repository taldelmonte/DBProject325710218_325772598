import customtkinter as ctk
from tkinter import ttk, messagebox
from database import get_db_connection

class BookingScreen(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("SkyBound - Booking Management")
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
            text="📅 Booking Management",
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
            placeholder_text="Enter exact Booking ID to find...",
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
            command=self.find_and_focus_booking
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
            "Booking.Treeview",
            background="#FFFFFF",
            foreground="#1E293B",
            rowheight=45,
            fieldbackground="#FFFFFF",
            font=("Segoe UI", 11),
            borderwidth=0
        )
        style.configure(
            "Booking.Treeview.Heading",
            background="#F1F5F9",
            foreground="#475569",
            font=("Segoe UI", 11, "bold"),
            rowheight=40,
            borderwidth=0
        )
        style.map("Booking.Treeview",
                  background=[('selected', '#0F2C59'), ('focus', '#0F2C59')],
                  foreground=[('selected', '#FFFFFF'), ('focus', '#FFFFFF')])

        columns = (
            "id",
            "date",
            "status",
            "customer",
            "route",
            "package",
            "payment_status",
            "amount",
            "travelers",
            "agent"
        )
        self.tree = ttk.Treeview(self.table_container, columns=columns, show="headings", style="Booking.Treeview")

        # יישור אחיד של כל הכותרות לשמאל (w)
        self.tree.heading("id", text="Booking ID", anchor="w")
        self.tree.heading("date", text="Date", anchor="w")
        self.tree.heading("status", text="Status", anchor="w")
        self.tree.heading("customer", text="Customer", anchor="w")
        self.tree.heading("route", text="Flight Route", anchor="w")
        self.tree.heading("package", text="Package", anchor="w")
        self.tree.heading("payment_status", text="Payment Status", anchor="w")
        self.tree.heading("amount", text="Amount", anchor="w")
        self.tree.heading("travelers", text="Total Passengers", anchor="w")
        self.tree.heading("agent", text="Agent", anchor="w")

        # התאמת יישור השורות הפנימיות שיהיה זהה לחלוטין לכותרות
        self.tree.column("id", width=85, anchor="w")
        self.tree.column("date", width=100, anchor="w")
        self.tree.column("status", width=100, anchor="w")
        self.tree.column("customer", width=170, anchor="w")
        self.tree.column("route", width=320, anchor="w")
        self.tree.column("package", width=180, anchor="w")
        self.tree.column("payment_status", width=130, anchor="w")
        self.tree.column("amount", width=100, anchor="w")
        self.tree.column("travelers", width=130, anchor="w")
        self.tree.column("agent", width=140, anchor="w")

        # --- החליפי את שורת ה-pack המקורית של ה-tree במקטע הבא: ---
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

        self.add_btn = ctk.CTkButton(self.btn_frame, text="➕ Add New Booking", height=40, corner_radius=8,
                                     fg_color="#10B981", hover_color="#059669", font=ctk.CTkFont(weight="bold"),
                                     command=self.open_add_dialog)
        self.add_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.update_btn = ctk.CTkButton(self.btn_frame, text="🔄 Update Selected", height=40, corner_radius=8,
                                        fg_color="#F59E0B", hover_color="#D97706", font=ctk.CTkFont(weight="bold"),
                                        command=self.open_update_dialog)
        self.update_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.delete_btn = ctk.CTkButton(self.btn_frame, text="❌ Delete Selected", height=40, corner_radius=8,
                                        fg_color="#EF4444", hover_color="#DC2626", font=ctk.CTkFont(weight="bold"),
                                        command=self.delete_booking)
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
                # שליפת העמודות המדויקות לפי הסדר ב-pgAdmin שלך
                cursor.execute("""
                    SELECT 
                        b.bookingid,
                        b.bookingdate,
                        b.status,

                        CONCAT(c.firstname, ' ', c.lastname) AS customer_name,

                        CONCAT(
                            COALESCE(origin.city, 'Unknown'),
                            ' → ',
                            COALESCE(final.city, 'Unknown'),
                            ' | ',
                            COALESCE(f.departuredate::text, '')
                        ) AS flight_route,

                        CASE 
                            WHEN tp.packageid IS NULL THEN 'None'
                            ELSE tp.packagename
                        END AS package_name,

                        CASE 
                            WHEN p.paymentid IS NULL THEN 'None'
                            ELSE COALESCE(p.payment_status, 'None')
                        END AS payment_status,

                        CASE 
                            WHEN p.paymentid IS NULL THEN 'None'
                            ELSE p.amount::text
                        END AS amount,

                        CASE 
                           WHEN b.travelers_count IS NULL THEN 'None'
                           ELSE b.travelers_count::text
                        END AS travelers_count,

                        CASE 
                            WHEN a.agent_id IS NULL THEN 'None'
                            ELSE CONCAT(a.first_name, ' ', a.last_name)
                        END AS agent_name

                    FROM public.booking b
                    LEFT JOIN public.flight f 
                        ON b.flightid = f.flightid
                    LEFT JOIN public.destination origin 
                        ON f.origindestinationid = origin.destinationid
                    LEFT JOIN public.destination final 
                        ON f.finaldestinationid = final.destinationid
                    LEFT JOIN public.customer c 
                        ON b.customerid = c.customerid
                    LEFT JOIN public.travelpackage tp 
                        ON b.packageid = tp.packageid
                    LEFT JOIN public.payment p 
                        ON b.paymentid = p.paymentid
                    LEFT JOIN public.agents a 
                        ON b.agent_id = a.agent_id
                    ORDER BY b.bookingid
                """)
                rows = cursor.fetchall()

                print(f"Loaded {len(rows)} bookings from database")

                for index, row in enumerate(rows):
                    tag = "even" if index % 2 == 0 else "odd"
                    item_id = self.tree.insert("", "end", values=row, tags=(tag,))

                    self.row_map[item_id] = {
                        "id": str(row[0]).strip().lower()
                    }

                self.tree.tag_configure("even", background="#FFFFFF")
                self.tree.tag_configure("odd", background="#F8FAFC")

                cursor.close()
                conn.close()
            except Exception as e:
                self.show_modern_message("Database Error", f"Failed to load bookings:\n{e}", is_error=True)

    def find_and_focus_booking(self):
        search_query = self.search_entry.get().strip().lower()
        if not search_query:
            self.show_modern_message("Search Empty", "Please type a Booking ID to look up.", is_error=True)
            return

        found_item = None
        for item_id, info in self.row_map.items():
            if search_query == info["id"]:
                found_item = item_id
                break

        if found_item:
            self.tree.selection_clear()
            self.tree.selection_set(found_item)
            self.tree.focus(found_item)
            self.tree.see(found_item)
        else:
            self.tree.selection_clear()
            self.show_modern_message("Not Found", f"No booking found with exact ID matching: '{self.search_entry.get()}'", is_error=True)

    # --- מנגנון הוספה: מפתח רץ החל מ-40000 כולל ---
    def open_add_dialog(self):
        next_id = 40000
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT MAX(bookingid) FROM public.booking;")
                max_id = cursor.fetchone()[0]
                if max_id and max_id >= 40000:
                    next_id = max_id + 1
                cursor.close()
                conn.close()
            except Exception as e:
                print(f"Error generating ID: {e}")

        dialog = ctk.CTkToplevel(self)
        dialog.title("Create New Booking")
        dialog.geometry("450x620")  # גובה מורחב בשביל כל המפתחות הזרים
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(dialog, text="➕ Create Flight Booking", font=ctk.CTkFont(size=18, weight="bold"), text_color="#0F2C59").pack(pady=(12, 2))
        ctk.CTkLabel(dialog, text=f"Assigned Booking ID: {next_id}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#10B981").pack(pady=(0, 5))

        entries = {}
        fields = [
            ("Booking Date (YYYY-MM-DD)", "date"),
            ("Status (Confirmed/Pending/Cancelled)", "status"),
            ("Flight ID", "flight"),
            ("Customer ID", "customer"),
            ("Package ID (Optional)", "package"),
            ("Payment ID", "payment"),
            ("Travelers Count", "travelers"),
            ("Agent ID", "agent")
        ]

        for label_text, key in fields:
            f = ctk.CTkFrame(dialog, fg_color="transparent")
            f.pack(fill="x", padx=40, pady=1)
            ctk.CTkLabel(f, text=label_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748B").pack(anchor="w")
            entries[key] = ctk.CTkEntry(f, height=28, corner_radius=6, border_color="#CBD5E1")
            entries[key].pack(fill="x")

        def save_new():
            conn_ins = get_db_connection()
            if conn_ins:
                try:
                    cursor = conn_ins.cursor()
                    cursor.execute(
                        "INSERT INTO public.booking (bookingid, bookingdate, status, flightid, customerid, packageid, paymentid, travelers_count, agent_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s);",
                        (next_id,
                         entries["date"].get().strip() or None,
                         entries["status"].get().strip() or None,
                         int(entries["flight"].get().strip()) if entries["flight"].get().strip() else None,
                         int(entries["customer"].get().strip()) if entries["customer"].get().strip() else None,
                         int(entries["package"].get().strip()) if entries["package"].get().strip() else None,
                         int(entries["payment"].get().strip()) if entries["payment"].get().strip() else None,
                         int(entries["travelers"].get().strip()) if entries["travelers"].get().strip() else None,
                         int(entries["agent"].get().strip()) if entries["agent"].get().strip() else None)
                    )
                    conn_ins.commit()
                    cursor.close()
                    conn_ins.close()
                    dialog.destroy()
                    self.load_data()
                    self.show_modern_message("Success", "New flight booking created successfully!")
                except Exception as ex:
                    self.show_modern_message("SQL Error", f"Failed to save booking:\n{ex}", is_error=True)

        ctk.CTkButton(dialog, text="Save Booking", fg_color="#10B981", hover_color="#059669", font=ctk.CTkFont(weight="bold"), command=save_new).pack(pady=15, padx=40, fill="x")

    # --- מנגנון עדכון חכם ---
    def open_update_dialog(self):
        selected = self.tree.selection()
        search_id = self.search_entry.get().strip()

        booking_id = None
        if selected:
            booking_id = self.tree.item(selected[0], "values")[0]
        elif search_id.isdigit():
            booking_id = search_id

        if not booking_id:
            self.show_modern_message("Action Required", "Please select a row from the table or type a valid Booking ID in the search box first.", is_error=True)
            return

        conn = get_db_connection()
        current_data = None
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT bookingdate, status, flightid, customerid, packageid, paymentid, travelers_count, agent_id FROM public.booking WHERE bookingid = %s;", (booking_id,))
                current_data = cursor.fetchone()
                cursor.close()
                conn.close()
            except Exception as e:
                print(e)

        if not current_data:
            self.show_modern_message("Not Found", f"No booking found with ID: {booking_id}", is_error=True)
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Update Booking #{booking_id}")
        dialog.geometry("450x620")
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(dialog, text=f"🔄 Edit Booking Records #{booking_id}", font=ctk.CTkFont(size=18, weight="bold"), text_color="#0F2C59").pack(pady=15)

        entries = {}
        fields = [
            ("Booking Date (YYYY-MM-DD)", "date"),
            ("Status", "status"),
            ("Flight ID", "flight"),
            ("Customer ID", "customer"),
            ("Package ID", "package"),
            ("Payment ID", "payment"),
            ("Travelers Count", "travelers"),
            ("Agent ID", "agent")
        ]

        for index, (label_text, key) in enumerate(fields):
            f = ctk.CTkFrame(dialog, fg_color="transparent")
            f.pack(fill="x", padx=40, pady=1)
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
                        "UPDATE public.booking SET bookingdate=%s, status=%s, flightid=%s, customerid=%s, packageid=%s, paymentid=%s, travelers_count=%s, agent_id=%s WHERE bookingid=%s;",
                        (entries["date"].get().strip() or None,
                         entries["status"].get().strip() or None,
                         int(entries["flight"].get().strip()) if entries["flight"].get().strip() else None,
                         int(entries["customer"].get().strip()) if entries["customer"].get().strip() else None,
                         int(entries["package"].get().strip()) if entries["package"].get().strip() else None,
                         int(entries["payment"].get().strip()) if entries["payment"].get().strip() else None,
                         int(entries["travelers"].get().strip()) if entries["travelers"].get().strip() else None,
                         int(entries["agent"].get().strip()) if entries["agent"].get().strip() else None,
                         booking_id)
                    )
                    conn_upd.commit()
                    cursor.close()
                    conn_upd.close()
                    dialog.destroy()
                    self.load_data()
                    self.show_modern_message("Success", "Booking information updated successfully!")
                except Exception as ex:
                    self.show_modern_message("SQL Error", f"Failed to save changes:\n{ex}", is_error=True)

        ctk.CTkButton(dialog, text="Save Changes", fg_color="#F59E0B", hover_color="#D97706", font=ctk.CTkFont(weight="bold"), command=save_update).pack(pady=15, padx=40, fill="x")

    # --- מנגנון מחיקה מאובטח: הגנה מפני מפתח זר בטבלת התשלומים (payment) ---
    def delete_booking(self):
        selected = self.tree.selection()
        if not selected:
            self.show_modern_message(
                "Selection Missing",
                "Please select a booking row from the table to delete.",
                is_error=True
            )
            return

        booking_id = self.tree.item(selected[0], "values")[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete Booking #{booking_id}?"
        )

        if not confirm:
            return

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()

                cursor.execute(
                    "DELETE FROM public.booking WHERE bookingid = %s;",
                    (booking_id,)
                )

                conn.commit()
                cursor.close()
                conn.close()

                self.load_data()
                self.show_modern_message(
                    "Success",
                    f"Booking #{booking_id} has been deleted successfully."
                )

            except Exception as e:
                self.show_modern_message(
                    "Database Error",
                    "The booking could not be deleted.\n"
                    "It may be blocked by database rules or triggers.\n\n"
                    f"{e}",
                    is_error=True
                )