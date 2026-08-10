import customtkinter as ctk
from tkinter import messagebox, filedialog
import sqlite3
from datetime import datetime, timedelta
import database

class TiffinFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path

        # Grid config
        self.grid_columnconfigure(0, weight=2, minsize=350)
        self.grid_columnconfigure(1, weight=3, minsize=450)
        self.grid_rowconfigure(0, weight=1)

        # Left Column: Add Subscription Form
        self.form_frame = ctk.CTkFrame(self, corner_radius=15)
        self.form_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.setup_form()

        # Right Column: Active/Past Subscriptions list
        self.list_frame = ctk.CTkFrame(self, corner_radius=15)
        self.list_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.setup_list()

    def setup_form(self):
        # Form Title
        self.form_title = ctk.CTkLabel(self.form_frame, text="New Tiffin Subscription", font=ctk.CTkFont(size=20, weight="bold"))
        self.form_title.pack(pady=20, padx=20, anchor="w")

        # Name
        ctk.CTkLabel(self.form_frame, text="Customer Name:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.name_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Customer Full Name", height=35)
        self.name_entry.pack(fill="x", padx=20, pady=(0, 10))

        # Phone
        ctk.CTkLabel(self.form_frame, text="Phone Number:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.phone_entry = ctk.CTkEntry(self.form_frame, placeholder_text="10 digit number", height=35)
        self.phone_entry.pack(fill="x", padx=20, pady=(0, 10))

        # Address
        ctk.CTkLabel(self.form_frame, text="Delivery Address:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.address_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Delivery Details", height=35)
        self.address_entry.pack(fill="x", padx=20, pady=(0, 10))

        # Category (Fixed to Veg based on user requirement)
        ctk.CTkLabel(self.form_frame, text="Category:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.category_label = ctk.CTkLabel(self.form_frame, text="Veg Tiffin (Only Veg Available)", font=ctk.CTkFont(weight="bold", size=13), text_color="#2eb85c", anchor="w")
        self.category_label.pack(fill="x", padx=20, pady=(0, 10))

        # Plan type: Monthly vs Occasionally
        ctk.CTkLabel(self.form_frame, text="Plan Type:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.plan_combo = ctk.CTkComboBox(self.form_frame, values=["Monthly", "Occasionally"], height=35, command=self.update_price_estimate)
        self.plan_combo.pack(fill="x", padx=20, pady=(0, 10))

        # Start Date
        ctk.CTkLabel(self.form_frame, text="Start Date (YYYY-MM-DD):", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.start_date_entry = ctk.CTkEntry(self.form_frame, height=35)
        self.start_date_entry.pack(fill="x", padx=20, pady=(0, 10))
        self.start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        # Price Paid
        ctk.CTkLabel(self.form_frame, text="Price/Cost:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.price_entry = ctk.CTkEntry(self.form_frame, placeholder_text="e.g. 3000.00", height=35)
        self.price_entry.pack(fill="x", padx=20, pady=(0, 15))
        
        # Initial estimate filling
        self.update_price_estimate("Monthly")

        # Save Button
        self.btn_save = ctk.CTkButton(self.form_frame, text="Add Subscription", command=self.save_subscription, height=40, fg_color="#2eb85c", hover_color="#229949")
        self.btn_save.pack(fill="x", padx=20, pady=(10, 10))

    def setup_list(self):
        # Header
        header = ctk.CTkLabel(self.list_frame, text="Tiffin Subscriptions", font=ctk.CTkFont(size=20, weight="bold"))
        header.pack(pady=20, padx=20, anchor="w")

        # Search / Filter Bar
        filter_container = ctk.CTkFrame(self.list_frame, fg_color="transparent")
        filter_container.pack(fill="x", padx=20, pady=(0, 10))

        self.search_entry = ctk.CTkEntry(filter_container, placeholder_text="Search subscribers name/phone...", height=35)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.search_entry.bind("<KeyRelease>", lambda e: self.load_subscriptions())

        self.status_filter = ctk.CTkComboBox(filter_container, values=["All Subscriptions", "Active", "Completed"], height=35, command=lambda v: self.load_subscriptions())
        self.status_filter.pack(side="right", padx=(0, 0))

        # Subscriptions list Scroll Area
        self.scroll_frame = ctk.CTkScrollableFrame(self.list_frame, fg_color="transparent")
        self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_subscriptions()

    def update_price_estimate(self, value):
        self.price_entry.delete(0, 'end')
        if value == "Monthly":
            self.price_entry.insert(0, "3000.00") # Sample estimate
        else:
            self.price_entry.insert(0, "120.00")  # Sample price per delivery

    def save_subscription(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        address = self.address_entry.get().strip()
        plan_type = self.plan_combo.get()
        start_date_str = self.start_date_entry.get().strip()
        price_str = self.price_entry.get().strip()

        if not name or not phone or not address or not start_date_str or not price_str:
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Invalid Start Date format. Use YYYY-MM-DD.")
            return

        try:
            price = float(price_str)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid price amount.")
            return

        # Calculate End Date
        if plan_type == "Monthly":
            end_date = start_date + timedelta(days=30)
            end_date_str = end_date.strftime("%Y-%m-%d")
        else:
            end_date_str = None # Occasional subscriptions have no fixed end date

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            cursor.execute("""
            INSERT INTO tiffin_subscriptions (customer_name, customer_phone, customer_address, category, plan_type, start_date, end_date, price, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'Active')
            """, (name, phone, address, 'Veg', plan_type, start_date_str, end_date_str, price))
            conn.commit()

            sub_id = cursor.lastrowid
            messagebox.showinfo("Success", "Tiffin subscription added successfully!")
            
            # Print simulation receipt
            self.print_subscription_receipt(sub_id, name, phone, address, plan_type, start_date_str, end_date_str, price)

            self.clear_form()
            self.load_subscriptions()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save subscription: {e}")
        finally:
            conn.close()

    def clear_form(self):
        self.name_entry.delete(0, 'end')
        self.phone_entry.delete(0, 'end')
        self.address_entry.delete(0, 'end')
        self.plan_combo.set("Monthly")
        self.start_date_entry.delete(0, 'end')
        self.start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.update_price_estimate("Monthly")

    def toggle_status(self, sub_id, current_status):
        new_status = "Completed" if current_status == "Active" else "Active"
        if messagebox.askyesno("Confirm Status Change", f"Change status of this subscription to '{new_status}'?"):
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("UPDATE tiffin_subscriptions SET status = ? WHERE id = ?", (new_status, sub_id))
            conn.commit()
            conn.close()
            self.load_subscriptions()

    def load_subscriptions(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        search_query = self.search_entry.get().strip()
        status_sel = self.status_filter.get()

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        sql = "SELECT * FROM tiffin_subscriptions WHERE 1=1"
        params = []

        if search_query:
            sql += " AND (customer_name LIKE ? OR customer_phone LIKE ?)"
            params.append(f"%{search_query}%")
            params.append(f"%{search_query}%")

        if status_sel and status_sel != "All Subscriptions":
            sql += " AND status = ?"
            params.append(status_sel)

        sql += " ORDER BY id DESC"
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        conn.close()

        for row in rows:
            sub = dict(row)
            
            # Card Panel
            card = ctk.CTkFrame(self.scroll_frame)
            card.pack(fill="x", pady=5, padx=5)

            # Left side content
            info_frame = ctk.CTkFrame(card, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

            title_lbl = ctk.CTkLabel(info_frame, text=f"{sub['customer_name']} ({sub['customer_phone']})", font=ctk.CTkFont(size=14, weight="bold"), anchor="w")
            title_lbl.pack(fill="x", anchor="w")

            addr_lbl = ctk.CTkLabel(info_frame, text=f"Address: {sub['customer_address']}", font=ctk.CTkFont(size=12), anchor="w")
            addr_lbl.pack(fill="x", anchor="w")

            # Dates information
            date_info = f"Start: {sub['start_date']}"
            if sub['end_date']:
                date_info += f" | End: {sub['end_date']}"
            else:
                date_info += " | Plan: Occasionally"

            dates_lbl = ctk.CTkLabel(info_frame, text=date_info, font=ctk.CTkFont(size=12, slant="italic"), text_color="gray", anchor="w")
            dates_lbl.pack(fill="x", anchor="w")

            plan_price_text = f"Plan: {sub['plan_type']} ({sub['category']}) | Paid: ₹{sub['price']:.2f}"
            plan_price_lbl = ctk.CTkLabel(info_frame, text=plan_price_text, font=ctk.CTkFont(size=12, weight="bold"), text_color="#2eb85c", anchor="w")
            plan_price_lbl.pack(fill="x", anchor="w")

            # Right side status + action
            action_frame = ctk.CTkFrame(card, fg_color="transparent")
            action_frame.pack(side="right", padx=10)

            status_color = "#2eb85c" if sub['status'] == "Active" else "gray"
            status_btn = ctk.CTkButton(
                action_frame, 
                text=sub['status'], 
                width=80, 
                height=30, 
                fg_color=status_color,
                hover_color="#229949" if sub['status'] == "Active" else "#3b3b3b",
                command=lambda s_id=sub['id'], st=sub['status']: self.toggle_status(s_id, st)
            )
            status_btn.pack(pady=5)

            receipt_btn = ctk.CTkButton(
                action_frame, 
                text="Invoice", 
                width=80, 
                height=30, 
                fg_color="#321fdb",
                hover_color="#2215a3",
                command=lambda s=sub: self.print_subscription_receipt(s['id'], s['customer_name'], s['customer_phone'], s['customer_address'], s['plan_type'], s['start_date'], s['end_date'], s['price'])
            )
            receipt_btn.pack(pady=5)

    def print_subscription_receipt(self, sub_id, name, phone, address, plan_type, start_date, end_date, price):
        invoice_text = f"""
========================================
    TIFFIN SERVICE INVOICE (VEG)
========================================
Invoice ID: #TIF-{sub_id}
Customer Name: {name}
Phone Number: {phone}
Delivery Address: {address}
----------------------------------------
Plan Selected: {plan_type} Tiffin
Category: Veg Only
Start Date: {start_date}
End Date: {end_date if end_date else "N/A (Occasional)"}
----------------------------------------
AMOUNT PAID:                     ₹{price:>7.2f}
========================================
   Thank you for subscribing to us!
========================================
"""
        # Save invoice to text file
        file_name = f"Tiffin_Invoice_{sub_id}.txt"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(invoice_text)
        messagebox.showinfo("Invoice Saved", f"Tiffin invoice printed to {file_name}")
