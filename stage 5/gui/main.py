import customtkinter as ctk
from tkinter import messagebox
from customer_screen import CustomerScreen
from agent_screen import AgentScreen
from aircraft_screen import AircraftScreen
from booking_screen import BookingScreen
from generic_crud_screen import GenericCrudScreen
from relationship_screen import RelationshipScreen
from analytics_screen import AnalyticsScreen
from customer_portal_screen import CustomerPortalScreen

# General Design Configuration
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class MainMenuApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("SkyBound - Aviation & Travel Management System")
        self.geometry("1050x760")
        self.resizable(False, False)
        self.configure(fg_color="#F5F7FA")

        self.build_manager_dashboard()

        # Start with role selection screen
        self.withdraw()
        self.after(100, self.open_start_screen)

    def build_manager_dashboard(self):
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(pady=(30, 16))

        self.main_title = ctk.CTkLabel(
            self.header_frame,
            text="🛫 SkyBound Manager Dashboard",
            font=ctk.CTkFont(family="Helvetica", size=34, weight="bold"),
            text_color="#0F2C59"
        )
        self.main_title.pack()

        self.subtitle = ctk.CTkLabel(
            self.header_frame,
            text="Aviation Logistics & Travel Package Control Center",
            font=ctk.CTkFont(family="Helvetica", size=13, slant="italic"),
            text_color="#5A6A85"
        )
        self.subtitle.pack(pady=(5, 0))

        self.grid_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.grid_frame.pack(fill="both", expand=True, padx=30, pady=10)
        self.grid_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Column 1: Customers & Bookings
        self.col1 = ctk.CTkFrame(
            self.grid_frame,
            corner_radius=15,
            fg_color="#EBF1F6"
        )
        self.col1.grid(row=0, column=0, sticky="nsew", padx=10)

        ctk.CTkLabel(
            self.col1,
            text="Customers & Bookings",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#1A4D80"
        ).pack(pady=15)

        self.add_manager_button(
            self.col1,
            "Manage Customers",
            lambda: self.open_crud_screen("customer")
        )

        self.add_manager_button(
            self.col1,
            "Manage Bookings",
            lambda: self.open_crud_screen("booking")
        )

        self.add_manager_button(
            self.col1,
            "Customer Payments",
            lambda: self.open_crud_screen("payment")
        )

        self.add_manager_button(
            self.col1,
            "Summary History",
            lambda: self.open_crud_screen("customer_summary_history")
        )

        # Column 2: Flights & Logistics
        self.col2 = ctk.CTkFrame(
            self.grid_frame,
            corner_radius=15,
            fg_color="#EBF1F6"
        )
        self.col2.grid(row=0, column=1, sticky="nsew", padx=10)

        ctk.CTkLabel(
            self.col2,
            text="Flights & Logistics",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#1A4D80"
        ).pack(pady=15)

        self.add_manager_button(
            self.col2,
            "Flight Schedule",
            lambda: self.open_crud_screen("flight")
        )

        self.add_manager_button(
            self.col2,
            "Manage Pilots",
            lambda: self.open_crud_screen("pilot")
        )

        self.add_manager_button(
            self.col2,
            "Manage Aircraft",
            lambda: self.open_crud_screen("aircraft")
        )

        self.add_manager_button(
            self.col2,
            "Flight Destinations",
            lambda: self.open_crud_screen("destination")
        )

        self.add_manager_button(
            self.col2,
            "Flight Operations",
            lambda: self.open_crud_screen("operates")
        )

        # Column 3: Packages & Agents
        self.col3 = ctk.CTkFrame(
            self.grid_frame,
            corner_radius=15,
            fg_color="#EBF1F6"
        )
        self.col3.grid(row=0, column=2, sticky="nsew", padx=10)

        ctk.CTkLabel(
            self.col3,
            text="Packages & Agents",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#1A4D80"
        ).pack(pady=15)

        self.add_manager_button(
            self.col3,
            "Travel Packages",
            lambda: self.open_crud_screen("travelpackage")
        )

        self.add_manager_button(
            self.col3,
            "Package Destinations",
            lambda: self.open_crud_screen("partof")
        )

        self.add_manager_button(
            self.col3,
            "Hotel Management",
            lambda: self.open_crud_screen("hotels")
        )

        self.add_manager_button(
            self.col3,
            "Travel Agents",
            lambda: self.open_crud_screen("agents")
        )

        self.add_manager_button(
            self.col3,
            "Program Log",
            lambda: self.open_crud_screen("program_log")
        )

        # Bottom Panel: Reports, Functions & Procedures
        self.bottom_frame = ctk.CTkFrame(
            self,
            height=110,
            corner_radius=15,
            fg_color="#D1DFEC"
        )
        self.bottom_frame.pack(fill="x", padx=40, pady=(18, 30))

        self.analytics_btn = ctk.CTkButton(
            self.bottom_frame,
            text="Open Reports & Advanced Actions Dashboard",
            font=ctk.CTkFont(size=15, weight="bold"),
            fg_color="#0F2C59",
            hover_color="#0A1D3A",
            command=self.open_analytics_screen
        )
        self.analytics_btn.pack(
            expand=True,
            padx=20,
            pady=(14, 8),
            fill="x"
        )

        self.back_to_start_btn = ctk.CTkButton(
            self.bottom_frame,
            text="Back to Role Selection",
            font=ctk.CTkFont(size=13, weight="bold"),
            fg_color="#64748B",
            hover_color="#475569",
            command=self.return_to_start_from_manager
        )
        self.back_to_start_btn.pack(
            expand=True,
            padx=20,
            pady=(0, 14),
            fill="x"
        )

    def add_manager_button(self, parent, text, command):
        ctk.CTkButton(
            parent,
            text=text,
            fg_color="#1F6AA5",
            hover_color="#144973",
            command=command
        ).pack(pady=7, padx=20, fill="x")

    def open_start_screen(self):
        self.start_window = ctk.CTkToplevel(self)
        self.start_window.title("SkyBound - Choose Access")
        self.start_window.geometry("820x560")
        self.start_window.resizable(False, False)
        self.start_window.configure(fg_color="#F6F8FC")
        self.start_window.grab_set()

        self.start_window.protocol("WM_DELETE_WINDOW", self.destroy)

        self.start_window.update_idletasks()
        x = (self.start_window.winfo_screenwidth() // 2) - (820 // 2)
        y = (self.start_window.winfo_screenheight() // 2) - (560 // 2)
        self.start_window.geometry(f"+{x}+{y}")

        header_frame = ctk.CTkFrame(
            self.start_window,
            fg_color="transparent"
        )
        header_frame.pack(fill="x", padx=50, pady=(45, 25))

        logo_row = ctk.CTkFrame(header_frame, fg_color="transparent")
        logo_row.pack(anchor="center")

        ctk.CTkLabel(
            logo_row,
            text="✈️",
            width=44,
            height=44,
            fg_color="#5B3DF5",
            corner_radius=12,
            text_color="#FFFFFF",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(side="left", padx=(0, 12))

        ctk.CTkLabel(
            logo_row,
            text="SKYBOUND",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#231A5A"
        ).pack(side="left")

        ctk.CTkLabel(
            header_frame,
            text="Choose how you want to enter the system",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#0F2C59"
        ).pack(anchor="center", pady=(28, 4))

        ctk.CTkLabel(
            header_frame,
            text="Customer view is for browsing travel options. Manager view is for managing the database.",
            font=ctk.CTkFont(size=13),
            text_color="#64748B"
        ).pack(anchor="center")

        cards_frame = ctk.CTkFrame(
            self.start_window,
            fg_color="transparent"
        )
        cards_frame.pack(fill="both", expand=True, padx=55, pady=(10, 35))
        cards_frame.grid_columnconfigure(0, weight=1)
        cards_frame.grid_columnconfigure(1, weight=1)

        customer_card = ctk.CTkFrame(
            cards_frame,
            fg_color="#FFFFFF",
            corner_radius=22,
            border_width=1,
            border_color="#E2E8F0"
        )
        customer_card.grid(row=0, column=0, padx=16, sticky="nsew")

        ctk.CTkLabel(
            customer_card,
            text="👤",
            font=ctk.CTkFont(size=42),
            text_color="#231A5A"
        ).pack(pady=(28, 10))

        ctk.CTkLabel(
            customer_card,
            text="Customer Portal",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#231A5A"
        ).pack(pady=(0, 8))

        ctk.CTkLabel(
            customer_card,
            text="Enter a customer ID to view customer details, choose a package and choose a flight.",
            font=ctk.CTkFont(size=13),
            text_color="#64748B",
            wraplength=270,
            justify="center"
        ).pack(padx=24, pady=(0, 16))

        self.customer_login_entry = ctk.CTkEntry(
            customer_card,
            height=38,
            corner_radius=10,
            placeholder_text="Customer ID, example: 1",
            fg_color="#F8FAFC",
            border_color="#CBD5E1"
        )
        self.customer_login_entry.pack(fill="x", padx=28, pady=(0, 14))
        self.customer_login_entry.insert(0, "1")

        ctk.CTkButton(
            customer_card,
            text="Enter as Customer",
            height=44,
            corner_radius=12,
            fg_color="#5B3DF5",
            hover_color="#4C2FE8",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.enter_as_customer
        ).pack(fill="x", padx=28, pady=(0, 28))

        manager_card = self.create_start_card(
            parent=cards_frame,
            icon="🛠️",
            title="Manager Dashboard",
            description="Manage customers, bookings, payments, flights, reports and database actions.",
            button_text="Enter as Manager",
            button_color="#1F6AA5",
            hover_color="#144973",
            command=self.enter_as_manager
        )
        manager_card.grid(row=0, column=1, padx=16, sticky="nsew")

    def create_start_card(
        self,
        parent,
        icon,
        title,
        description,
        button_text,
        button_color,
        hover_color,
        command
    ):
        card = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            corner_radius=22,
            border_width=1,
            border_color="#E2E8F0"
        )

        ctk.CTkLabel(
            card,
            text=icon,
            font=ctk.CTkFont(size=42),
            text_color="#231A5A"
        ).pack(pady=(32, 12))

        ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#231A5A"
        ).pack(pady=(0, 8))

        ctk.CTkLabel(
            card,
            text=description,
            font=ctk.CTkFont(size=13),
            text_color="#64748B",
            wraplength=270,
            justify="center"
        ).pack(padx=24, pady=(0, 26))

        ctk.CTkButton(
            card,
            text=button_text,
            height=44,
            corner_radius=12,
            fg_color=button_color,
            hover_color=hover_color,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=command
        ).pack(fill="x", padx=28, pady=(0, 28))

        return card

    def enter_as_customer(self):
        customer_id_text = self.customer_login_entry.get().strip()

        if not customer_id_text:
            messagebox.showerror(
                "Missing Customer ID",
                "Please enter a customer ID."
            )
            return

        try:
            customer_id = int(customer_id_text)

        except ValueError:
            messagebox.showerror(
                "Invalid Customer ID",
                "Customer ID must be a number."
            )
            return

        self.start_window.destroy()
        self.withdraw()

        customer_screen = CustomerPortalScreen(
            self,
            customer_id=customer_id,
            on_switch_to_admin=self.show_manager_dashboard
        )

        customer_screen.protocol(
            "WM_DELETE_WINDOW",
            lambda: self.return_to_start_from_customer(customer_screen)
        )

    def enter_as_manager(self):
        self.start_window.destroy()
        self.deiconify()

    def show_manager_dashboard(self):
        self.deiconify()

    def return_to_start_from_customer(self, customer_screen):
        customer_screen.destroy()
        self.withdraw()
        self.open_start_screen()

    def return_to_start_from_manager(self):
        self.withdraw()
        self.open_start_screen()

    def open_crud_screen(self, table_name):
        print(f"Opening CRUD interface for table: {table_name}")

        if table_name == "customer":
            CustomerScreen(self)

        elif table_name == "agents":
            AgentScreen(self)

        elif table_name == "aircraft":
            AircraftScreen(self)

        elif table_name == "booking":
            BookingScreen(self)

        elif table_name in ("partof", "operates"):
            RelationshipScreen(self, table_name)

        else:
            GenericCrudScreen(self, table_name)

    def open_analytics_screen(self):
        print("Opening Reports & Advanced Actions Dashboard")
        AnalyticsScreen(self)

    def open_customer_portal(self):
        print("Opening Customer Portal")
        self.withdraw()

        CustomerPortalScreen(
            self,
            customer_id=1,
            on_switch_to_admin=self.show_manager_dashboard
        )


if __name__ == "__main__":
    app = MainMenuApp()
    app.mainloop()