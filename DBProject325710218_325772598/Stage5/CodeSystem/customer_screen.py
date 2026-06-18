import customtkinter as ctk
from tkinter import ttk
from database import get_db_connection


class CustomerScreen(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        self.title("SkyBound - Customer Directory")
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
            text="👤 Customer Directory",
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
            placeholder_text="Enter ID or Name to find...",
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
            command=self.find_and_focus_customer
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
        style.map("Modern.Treeview",
                  background=[('selected', '#0F2C59'), ('focus', '#0F2C59')],
                  foreground=[('selected', '#FFFFFF'), ('focus', '#FFFFFF')])

        columns = ("id", "first_name", "last_name", "phone", "email", "country", "passport", "birth_date")
        self.tree = ttk.Treeview(self.table_container, columns=columns, show="headings", style="Modern.Treeview")

        # תיקון קריטי: יישור הכותרות עצמן לשמאל (w) כדי שיתאימו בדיוק לשורות שמתחתיהן!
        self.tree.heading("id", text="ID", anchor="w")
        self.tree.heading("first_name", text="First Name", anchor="w")
        self.tree.heading("last_name", text="Last Name", anchor="w")
        self.tree.heading("phone", text="Phone", anchor="w")
        self.tree.heading("email", text="Email", anchor="w")
        self.tree.heading("country", text="Country", anchor="w")
        self.tree.heading("passport", text="Passport", anchor="w")
        self.tree.heading("birth_date", text="Birth Date", anchor="w")

        # יישור תוכן השורות לשמאל (w)
        self.tree.column("id", width=60, anchor="w")
        self.tree.column("first_name", width=120, anchor="w")
        self.tree.column("last_name", width=120, anchor="w")
        self.tree.column("phone", width=130, anchor="w")
        self.tree.column("email", width=230, anchor="w")
        self.tree.column("country", width=110, anchor="w")
        self.tree.column("passport", width=120, anchor="w")
        self.tree.column("birth_date", width=110, anchor="w")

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

        # חיבור גלגלת העכבר
        self.tree.bind("<MouseWheel>", self.on_mouse_wheel)

        # --- תחתית המסך: כפתורי CRUD ---
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(fill="x", padx=40, pady=(15, 25))

        self.add_btn = ctk.CTkButton(self.btn_frame, text="➕ Add New Customer", height=40, corner_radius=8,
                                     fg_color="#10B981", hover_color="#059669", font=ctk.CTkFont(weight="bold"),
                                     command=self.open_add_dialog)
        self.add_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.update_btn = ctk.CTkButton(self.btn_frame, text="🔄 Update Selected", height=40, corner_radius=8,
                                        fg_color="#F59E0B", hover_color="#D97706", font=ctk.CTkFont(weight="bold"),
                                        command=self.open_update_dialog)
        self.update_btn.pack(side="left", padx=6, expand=True, fill="x")

        self.delete_btn = ctk.CTkButton(self.btn_frame, text="❌ Delete Selected", height=40, corner_radius=8,
                                        fg_color="#EF4444", hover_color="#DC2626", font=ctk.CTkFont(weight="bold"),
                                        command=self.delete_customer)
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

    def load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.row_map.clear()

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT customerid, firstname, lastname, phone, email, country, passportnumber, birth_date FROM public.customer ORDER BY customerid;")
                rows = cursor.fetchall()

                for index, row in enumerate(rows):
                    tag = "even" if index % 2 == 0 else "odd"
                    item_id = self.tree.insert("", "end", values=row, tags=(tag,))

                    self.row_map[item_id] = {
                        "id": str(row[0]).strip().lower(),
                        "first": str(row[1]).strip().lower(),
                        "last": str(row[2]).strip().lower()
                    }

                self.tree.tag_configure("even", background="#FFFFFF")
                self.tree.tag_configure("odd", background="#F8FAFC")

                cursor.close()
                conn.close()
            except Exception as e:
                self.show_modern_message("Database Error", f"Failed to load customers:\n{e}", is_error=True)

    def find_and_focus_customer(self):
        search_query = self.search_entry.get().strip().lower()
        if not search_query:
            self.show_modern_message("Search Empty", "Please type an ID or Name to look up.", is_error=True)
            return

        found_item = None
        for item_id, info in self.row_map.items():
            if search_query == info["id"] or search_query == info["first"] or search_query == info["last"]:
                found_item = item_id
                break

        if found_item:
            self.tree.selection_clear()
            self.tree.selection_set(found_item)
            self.tree.focus(found_item)
            self.tree.see(found_item)
        else:
            self.tree.selection_clear()
            self.show_modern_message("Not Found",
                                     f"No customer found with exact ID or Name matching: '{self.search_entry.get()}'",
                                     is_error=True)

    def open_add_dialog(self):
        next_id = 50500
        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT MAX(customerid) FROM public.customer;")
                max_id = cursor.fetchone()[0]
                if max_id and max_id >= 50500:
                    next_id = max_id + 1
                cursor.close()
                conn.close()
            except Exception as e:
                print(f"Error generating ID: {e}")

        dialog = ctk.CTkToplevel(self)
        dialog.title("Add New Customer")
        dialog.geometry("450x580")
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(dialog, text="➕ Create Customer Profile", font=ctk.CTkFont(size=18, weight="bold"),
                     text_color="#0F2C59").pack(pady=(12, 2))
        ctk.CTkLabel(dialog, text=f"Assigned Customer ID:  {next_id}", font=ctk.CTkFont(size=13, weight="bold"),
                     text_color="#10B981").pack(pady=(0, 5))

        entries = {}
        fields = [
            ("First Name", "first"),
            ("Last Name", "last"),
            ("Phone", "phone"),
            ("Email", "email"),
            ("Country", "country"),
            ("Passport", "passport"),
            ("Birth Date (YYYY-MM-DD)", "birth")
        ]

        for label_text, key in fields:
            f = ctk.CTkFrame(dialog, fg_color="transparent")
            f.pack(fill="x", padx=40, pady=1)
            ctk.CTkLabel(f, text=label_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748B").pack(
                anchor="w")
            entries[key] = ctk.CTkEntry(f, height=28, corner_radius=6, border_color="#CBD5E1")
            entries[key].pack(fill="x")

        def save_new():
            conn_ins = get_db_connection()
            if conn_ins:
                try:
                    cursor = conn_ins.cursor()
                    cursor.execute(
                        "INSERT INTO public.customer (customerid, firstname, lastname, phone, email, country, passportnumber, birth_date) VALUES (%s, %s, %s, %s, %s, %s, %s, %s);",
                        (next_id, entries["first"].get().strip() or None, entries["last"].get().strip() or None,
                         entries["phone"].get().strip() or None, entries["email"].get().strip() or None,
                         entries["country"].get().strip() or None, entries["passport"].get().strip() or None,
                         entries["birth"].get().strip() or None)
                    )
                    conn_ins.commit()
                    cursor.close()
                    conn_ins.close()
                    dialog.destroy()
                    self.load_data()
                    self.show_modern_message("Success", "New customer added successfully!")
                except Exception as ex:
                    self.show_modern_message("SQL Error", f"Failed to save profile:\n{ex}", is_error=True)

        ctk.CTkButton(dialog, text="Save Customer", fg_color="#10B981", hover_color="#059669",
                      font=ctk.CTkFont(weight="bold"), command=save_new).pack(pady=15, padx=40, fill="x")

    def open_update_dialog(self):
        selected = self.tree.selection()
        search_id = self.search_entry.get().strip()

        cust_id = None
        if selected:
            cust_id = self.tree.item(selected[0], "values")[0]
        elif search_id.isdigit():
            cust_id = search_id

        if not cust_id:
            self.show_modern_message("Action Required",
                                     "Please select a row from the table or type a valid Customer ID in the search box first.",
                                     is_error=True)
            return

        conn = get_db_connection()
        current_data = None
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(
                    "SELECT firstname, lastname, phone, email, country, passportnumber, birth_date FROM public.customer WHERE customerid = %s;",
                    (cust_id,))
                current_data = cursor.fetchone()
                cursor.close()
                conn.close()
            except Exception as e:
                print(e)

        if not current_data:
            self.show_modern_message("Not Found", f"No customer found with ID: {cust_id}", is_error=True)
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Update Customer #{cust_id}")
        dialog.geometry("450x550")
        dialog.resizable(False, False)
        dialog.configure(fg_color="#FFFFFF")
        dialog.grab_set()

        ctk.CTkLabel(dialog, text=f"🔄 Edit Customer Profile #{cust_id}", font=ctk.CTkFont(size=18, weight="bold"),
                     text_color="#0F2C59").pack(pady=15)

        entries = {}
        fields = [
            ("First Name", "first"),
            ("Last Name", "last"),
            ("Phone", "phone"),
            ("Email", "email"),
            ("Country", "country"),
            ("Passport", "passport"),
            ("Birth Date (YYYY-MM-DD)", "birth")
        ]

        for index, (label_text, key) in enumerate(fields):
            f = ctk.CTkFrame(dialog, fg_color="transparent")
            f.pack(fill="x", padx=40, pady=2)
            ctk.CTkLabel(f, text=label_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748B").pack(
                anchor="w")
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
                        "UPDATE public.customer SET firstname=%s, lastname=%s, phone=%s, email=%s, country=%s, passportnumber=%s, birth_date=%s WHERE customerid=%s;",
                        (entries["first"].get().strip() or None, entries["last"].get().strip() or None,
                         entries["phone"].get().strip() or None, entries["email"].get().strip() or None,
                         entries["country"].get().strip() or None, entries["passport"].get().strip() or None,
                         entries["birth"].get().strip() or None, cust_id)
                    )
                    conn_upd.commit()
                    cursor.close()
                    conn_upd.close()
                    dialog.destroy()
                    self.load_data()
                    self.show_modern_message("Success", "Customer profile updated successfully!")
                except Exception as ex:
                    self.show_modern_message("SQL Error", f"Failed to save changes:\n{ex}", is_error=True)

        ctk.CTkButton(dialog, text="Save Changes", fg_color="#F59E0B", hover_color="#D97706",
                      font=ctk.CTkFont(weight="bold"), command=save_update).pack(pady=15, padx=40, fill="x")

    def delete_customer(self):
        selected = self.tree.selection()
        if not selected:
            self.show_modern_message("Selection Missing", "Please select a customer row from the table to delete.",
                                     is_error=True)
            return

        cust_id = self.tree.item(selected[0], "values")[0]

        conn = get_db_connection()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM public.booking WHERE customerid = %s;", (cust_id,))
                booking_count = cursor.fetchone()[0]

                cursor.execute("SELECT COUNT(*) FROM public.customer_summary_history WHERE customerid = %s;",
                               (cust_id,))
                history_count = cursor.fetchone()[0]

                if booking_count > 0 or history_count > 0:
                    cursor.close()
                    conn.close()

                    error_msg = f"Cannot delete Customer #{cust_id}.\nThis record is referenced as a foreign key in:\n"
                    if booking_count > 0:
                        error_msg += f"• {booking_count} active booking(s)\n"
                    if history_count > 0:
                        error_msg += f"• Customer summary history logs\n"
                    error_msg += "\nPlease remove or update dependent records first."

                    self.show_modern_message("Integrity Block", error_msg, is_error=True)
                    return

                cursor.execute("DELETE FROM public.customer WHERE customerid = %s;", (cust_id,))
                conn.commit()
                cursor.close()
                conn.close()

                self.load_data()
                self.show_modern_message("Success", f"Customer #{cust_id} deleted successfully.")
            except Exception as e:
                self.show_modern_message("Database Error", f"An error occurred during deletion:\n{e}", is_error=True)