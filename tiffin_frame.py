# # # # import customtkinter as ctk
# # # # from tkinter import messagebox
# # # # import sqlite3
# # # # from datetime import datetime, timedelta
# # # # import database

# # # # class TiffinFrame(ctk.CTkFrame):
# # # #     def __init__(self, parent, db_path=database.DB_PATH):
# # # #         super().__init__(parent, fg_color="transparent")
# # # #         self.db_path = db_path

# # # #         self.grid_columnconfigure(0, weight=2, minsize=350)
# # # #         self.grid_columnconfigure(1, weight=3, minsize=450)
# # # #         self.grid_rowconfigure(0, weight=1)

# # # #         # Form Card Container
# # # #         self.form_frame = ctk.CTkFrame(
# # # #             self, 
# # # #             corner_radius=20, 
# # # #             fg_color="#14161d", 
# # # #             border_width=1, 
# # # #             border_color="#272a37"
# # # #         )
# # # #         self.form_frame.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="nsew")
# # # #         self.setup_form()

# # # #         # Subscriptions List Container
# # # #         self.list_frame = ctk.CTkFrame(
# # # #             self, 
# # # #             corner_radius=20, 
# # # #             fg_color="#14161d", 
# # # #             border_width=1, 
# # # #             border_color="#272a37"
# # # #         )
# # # #         self.list_frame.grid(row=0, column=1, padx=0, pady=0, sticky="nsew")
# # # #         self.setup_list()

# # # #     def setup_form(self):
# # # #         self.form_title = ctk.CTkLabel(self.form_frame, text="New Tiffin Plan", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff")
# # # #         self.form_title.pack(pady=(20, 15), padx=20, anchor="w")

# # # #         ctk.CTkLabel(self.form_frame, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
# # # #         self.name_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Full Name", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# # # #         self.name_entry.pack(fill="x", padx=20, pady=(0, 10))

# # # #         ctk.CTkLabel(self.form_frame, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
# # # #         self.phone_entry = ctk.CTkEntry(self.form_frame, placeholder_text="10 digit number", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# # # #         self.phone_entry.pack(fill="x", padx=20, pady=(0, 10))

# # # #         ctk.CTkLabel(self.form_frame, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
# # # #         self.address_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Delivery Details", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# # # #         self.address_entry.pack(fill="x", padx=20, pady=(0, 10))

# # # #         ctk.CTkLabel(self.form_frame, text="Plan Type", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
# # # #         self.plan_combo = ctk.CTkComboBox(self.form_frame, values=["Monthly", "Occasionally"], height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f", command=self.update_price_estimate)
# # # #         self.plan_combo.pack(fill="x", padx=20, pady=(0, 10))

# # # #         ctk.CTkLabel(self.form_frame, text="Start Date (YYYY-MM-DD)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
# # # #         self.start_date_entry = ctk.CTkEntry(self.form_frame, height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# # # #         self.start_date_entry.pack(fill="x", padx=20, pady=(0, 10))
# # # #         self.start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

# # # #         ctk.CTkLabel(self.form_frame, text="Total Fee Amount", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
# # # #         self.price_entry = ctk.CTkEntry(self.form_frame, placeholder_text="e.g. 3000.00", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# # # #         self.price_entry.pack(fill="x", padx=20, pady=(0, 15))
        
# # # #         self.update_price_estimate("Monthly")

# # # #         self.btn_save = ctk.CTkButton(self.form_frame, text="Add Subscription", command=self.save_subscription, height=42, corner_radius=12, fg_color="#2563eb", hover_color="#1d4ed8", font=ctk.CTkFont(weight="bold"))
# # # #         self.btn_save.pack(fill="x", padx=20, pady=(10, 15))

# # # #     def setup_list(self):
# # # #         header = ctk.CTkLabel(self.list_frame, text="Active Tiffin Subscriptions", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff")
# # # #         header.pack(pady=(20, 15), padx=20, anchor="w")

# # # #         filter_container = ctk.CTkFrame(self.list_frame, fg_color="transparent")
# # # #         filter_container.pack(fill="x", padx=20, pady=(0, 10))

# # # #         self.search_entry = ctk.CTkEntry(filter_container, placeholder_text="Search subscribers...", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# # # #         self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
# # # #         self.search_entry.bind("<KeyRelease>", lambda e: self.load_subscriptions())

# # # #         self.status_filter = ctk.CTkComboBox(filter_container, values=["All Subscriptions", "Active", "Completed"], height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f", command=lambda v: self.load_subscriptions())
# # # #         self.status_filter.pack(side="right")

# # # #         self.scroll_frame = ctk.CTkScrollableFrame(self.list_frame, fg_color="transparent")
# # # #         self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

# # # #         self.load_subscriptions()

# # # #     def update_price_estimate(self, value):
# # # #         self.price_entry.delete(0, 'end')
# # # #         if value == "Monthly":
# # # #             self.price_entry.insert(0, "3000.00")
# # # #         else:
# # # #             self.price_entry.insert(0, "120.00")

# # # #     def save_subscription(self):
# # # #         name = self.name_entry.get().strip()
# # # #         phone = self.phone_entry.get().strip()
# # # #         address = self.address_entry.get().strip()
# # # #         plan_type = self.plan_combo.get()
# # # #         start_date_str = self.start_date_entry.get().strip()
# # # #         price_str = self.price_entry.get().strip()

# # # #         if not name or not phone or not address or not start_date_str or not price_str:
# # # #             messagebox.showerror("Error", "All fields are required.")
# # # #             return

# # # #         try:
# # # #             start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
# # # #         except ValueError:
# # # #             messagebox.showerror("Error", "Invalid Date format (YYYY-MM-DD).")
# # # #             return

# # # #         try:
# # # #             price = float(price_str)
# # # #         except ValueError:
# # # #             messagebox.showerror("Error", "Enter valid numeric price.")
# # # #             return

# # # #         end_date_str = (start_date + timedelta(days=30)).strftime("%Y-%m-%d") if plan_type == "Monthly" else None

# # # #         conn = sqlite3.connect(self.db_path)
# # # #         cursor = conn.cursor()

# # # #         try:
# # # #             cursor.execute("""
# # # #             INSERT INTO tiffin_subscriptions (customer_name, customer_phone, customer_address, category, plan_type, start_date, end_date, price, status)
# # # #             VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'Active')
# # # #             """, (name, phone, address, 'Veg', plan_type, start_date_str, end_date_str, price))
# # # #             conn.commit()

# # # #             sub_id = cursor.lastrowid
# # # #             self.print_subscription_receipt(sub_id, name, phone, address, plan_type, start_date_str, end_date_str, price)
# # # #             self.clear_form()
# # # #             self.load_subscriptions()
# # # #         except Exception as e:
# # # #             messagebox.showerror("Error", f"Failed: {e}")
# # # #         finally:
# # # #             conn.close()

# # # #     def clear_form(self):
# # # #         self.name_entry.delete(0, 'end')
# # # #         self.phone_entry.delete(0, 'end')
# # # #         self.address_entry.delete(0, 'end')
# # # #         self.plan_combo.set("Monthly")
# # # #         self.start_date_entry.delete(0, 'end')
# # # #         self.start_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
# # # #         self.update_price_estimate("Monthly")

# # # #     def toggle_status(self, sub_id, current_status):
# # # #         new_status = "Completed" if current_status == "Active" else "Active"
# # # #         if messagebox.askyesno("Confirm", f"Change status to '{new_status}'?"):
# # # #             conn = sqlite3.connect(self.db_path)
# # # #             cursor = conn.cursor()
# # # #             cursor.execute("UPDATE tiffin_subscriptions SET status = ? WHERE id = ?", (new_status, sub_id))
# # # #             conn.commit()
# # # #             conn.close()
# # # #             self.load_subscriptions()

# # # #     def load_subscriptions(self):
# # # #         for widget in self.scroll_frame.winfo_children():
# # # #             widget.destroy()

# # # #         search_query = self.search_entry.get().strip()
# # # #         status_sel = self.status_filter.get()

# # # #         conn = sqlite3.connect(self.db_path)
# # # #         conn.row_factory = sqlite3.Row
# # # #         cursor = conn.cursor()

# # # #         sql = "SELECT * FROM tiffin_subscriptions WHERE 1=1"
# # # #         params = []

# # # #         if search_query:
# # # #             sql += " AND (customer_name LIKE ? OR customer_phone LIKE ?)"
# # # #             params.append(f"%{search_query}%")
# # # #             params.append(f"%{search_query}%")

# # # #         if status_sel and status_sel != "All Subscriptions":
# # # #             sql += " AND status = ?"
# # # #             params.append(status_sel)

# # # #         sql += " ORDER BY id DESC"
# # # #         cursor.execute(sql, params)
# # # #         rows = cursor.fetchall()
# # # #         conn.close()

# # # #         for row in rows:
# # # #             sub = dict(row)
            
# # # #             card = ctk.CTkFrame(
# # # #                 self.scroll_frame, 
# # # #                 corner_radius=14, 
# # # #                 fg_color="#1c1f2b", 
# # # #                 border_width=1, 
# # # #                 border_color="#272a37"
# # # #             )
# # # #             card.pack(fill="x", pady=4, padx=2)

# # # #             info_frame = ctk.CTkFrame(card, fg_color="transparent")
# # # #             info_frame.pack(side="left", fill="both", expand=True, padx=12, pady=10)

# # # #             title_lbl = ctk.CTkLabel(info_frame, text=f"{sub['customer_name']}  ({sub['customer_phone']})", font=ctk.CTkFont(size=14, weight="bold"), anchor="w", text_color="#ffffff")
# # # #             title_lbl.pack(fill="x", anchor="w")

# # # #             addr_lbl = ctk.CTkLabel(info_frame, text=f"Address: {sub['customer_address']}", font=ctk.CTkFont(size=11), text_color="#6c728f", anchor="w")
# # # #             addr_lbl.pack(fill="x", anchor="w")

# # # #             date_info = f"Start: {sub['start_date']}" + (f" | End: {sub['end_date']}" if sub['end_date'] else " | Plan: Occasional")
# # # #             dates_lbl = ctk.CTkLabel(info_frame, text=date_info, font=ctk.CTkFont(size=11), text_color="#a0a5c0", anchor="w")
# # # #             dates_lbl.pack(fill="x", anchor="w")

# # # #             plan_price_text = f"Plan: {sub['plan_type']} ({sub['category']}) | Paid: ₹{sub['price']:.2f}"
# # # #             plan_price_lbl = ctk.CTkLabel(info_frame, text=plan_price_text, font=ctk.CTkFont(size=12, weight="bold"), text_color="#4ade80", anchor="w")
# # # #             plan_price_lbl.pack(fill="x", anchor="w")

# # # #             action_frame = ctk.CTkFrame(card, fg_color="transparent")
# # # #             action_frame.pack(side="right", padx=10)

# # # #             is_active = sub['status'] == "Active"
# # # #             status_btn = ctk.CTkButton(
# # # #                 action_frame, 
# # # #                 text=sub['status'], 
# # # #                 width=80, height=30, corner_radius=8,
# # # #                 fg_color="#16a34a" if is_active else "#272a37",
# # # #                 hover_color="#15803d" if is_active else "#333a50",
# # # #                 command=lambda s_id=sub['id'], st=sub['status']: self.toggle_status(s_id, st)
# # # #             )
# # # #             status_btn.pack(pady=4)

# # # #             receipt_btn = ctk.CTkButton(
# # # #                 action_frame, 
# # # #                 text="Invoice", 
# # # #                 width=80, height=30, corner_radius=8,
# # # #                 fg_color="#2563eb", hover_color="#1d4ed8",
# # # #                 command=lambda s=sub: self.print_subscription_receipt(s['id'], s['customer_name'], s['customer_phone'], s['customer_address'], s['plan_type'], s['start_date'], s['end_date'], s['price'])
# # # #             )
# # # #             receipt_btn.pack(pady=4)

# # # #     def print_subscription_receipt(self, sub_id, name, phone, address, plan_type, start_date, end_date, price):
# # # #         invoice_text = f"""
# # # # ========================================
# # # #     TIFFIN SERVICE INVOICE (VEG)
# # # # ========================================
# # # # Invoice ID: #TIF-{sub_id}
# # # # Customer Name: {name}
# # # # Phone Number: {phone}
# # # # Delivery Address: {address}
# # # # ----------------------------------------
# # # # Plan Selected: {plan_type} Tiffin
# # # # Category: Veg Only
# # # # Start Date: {start_date}
# # # # End Date: {end_date if end_date else "N/A (Occasional)"}
# # # # ----------------------------------------
# # # # AMOUNT PAID:                     ₹{price:>7.2f}
# # # # ========================================
# # # #    Thank you for subscribing to us!
# # # # ========================================
# # # # """
# # # #         file_name = f"Tiffin_Invoice_{sub_id}.txt"
# # # #         with open(file_name, "w", encoding="utf-8") as f:
# # # #             f.write(invoice_text)
# # # #         messagebox.showinfo("Invoice Saved", f"Tiffin invoice printed to {file_name}")


# # # import customtkinter as ctk
# # # from tkinter import messagebox
# # # import sqlite3
# # # import os
# # # from PIL import Image, ImageEnhance
# # # from datetime import datetime
# # # import database

# # # class TiffinFrame(ctk.CTkFrame):
# # #     def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
# # #         super().__init__(parent, fg_color="transparent")
# # #         self.db_path = db_path
# # #         self.logo_path = logo_path
# # #         self.selected_sub_id = None

# # #         self.grid_columnconfigure(0, weight=2, minsize=320)
# # #         self.grid_columnconfigure(1, weight=3, minsize=480)
# # #         self.grid_rowconfigure(0, weight=1)

# # #         self.setup_background()

# # #         # Left Column: Add Customer Form
# # #         self.form_frame = ctk.CTkFrame(self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
# # #         self.form_frame.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="nsew")
# # #         self.setup_form()

# # #         # Right Column: Subscribers List & Tabular Meal Attendance Tracker
# # #         self.right_container = ctk.CTkFrame(self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
# # #         self.right_container.grid(row=0, column=1, sticky="nsew")
# # #         self.right_container.grid_columnconfigure(0, weight=1)
# # #         self.right_container.grid_rowconfigure(1, weight=1)

# # #         self.setup_tracker_view()

# # #     def setup_background(self):
# # #         if self.logo_path and os.path.exists(self.logo_path):
# # #             try:
# # #                 bg_img = Image.open(self.logo_path).convert("RGBA")
# # #                 alpha = bg_img.split()[3]
# # #                 alpha = ImageEnhance.Brightness(alpha).enhance(0.30)
# # #                 bg_img.putalpha(alpha)

# # #                 ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(420, 420))
# # #                 self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
# # #                 self.bg_label.place(relx=0.5, rely=0.5, anchor="center")
# # #             except Exception as e:
# # #                 print("Error setting wallpaper:", e)

# # #     def setup_form(self):
# # #         ctk.CTkLabel(self.form_frame, text="Add Tiffin Customer", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b").pack(pady=(18, 12), padx=16, anchor="w")

# # #         ctk.CTkLabel(self.form_frame, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# # #         self.name_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Full Name", height=36, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
# # #         self.name_entry.pack(fill="x", padx=16, pady=(0, 8))

# # #         ctk.CTkLabel(self.form_frame, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# # #         self.phone_entry = ctk.CTkEntry(self.form_frame, placeholder_text="10 digit number", height=36, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
# # #         self.phone_entry.pack(fill="x", padx=16, pady=(0, 8))

# # #         ctk.CTkLabel(self.form_frame, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# # #         self.address_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Address", height=36, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
# # #         self.address_entry.pack(fill="x", padx=16, pady=(0, 8))

# # #         ctk.CTkLabel(self.form_frame, text="Rate Per Tiffin (₹)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# # #         self.rate_entry = ctk.CTkEntry(self.form_frame, placeholder_text="e.g., 80.00", height=36, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
# # #         self.rate_entry.pack(fill="x", padx=16, pady=(0, 12))
# # #         self.rate_entry.insert(0, "80.00")

# # #         self.btn_save = ctk.CTkButton(self.form_frame, text="Add Customer", command=self.save_customer, height=40, corner_radius=10, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold"))
# # #         self.btn_save.pack(fill="x", padx=16, pady=(8, 12))

# # #     def setup_tracker_view(self):
# # #         # Top Selector Header
# # #         header = ctk.CTkFrame(self.right_container, fg_color="transparent")
# # #         header.pack(fill="x", padx=16, pady=(16, 8))

# # #         ctk.CTkLabel(header, text="Tiffin Attendance & Billing", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b").pack(side="left")

# # #         self.sub_selector = ctk.CTkComboBox(header, values=["Select Customer"], height=36, width=200, corner_radius=8, command=self.on_customer_selected)
# # #         self.sub_selector.pack(side="right")

# # #         # Meal Action Buttons
# # #         actions_bar = ctk.CTkFrame(self.right_container, fg_color="#f8fafc", corner_radius=10)
# # #         actions_bar.pack(fill="x", padx=16, pady=(0, 10))

# # #         ctk.CTkButton(actions_bar, text="🍱 Log Lunch", height=32, corner_radius=6, fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(weight="bold"), command=lambda: self.log_meal("Lunch")).pack(side="left", padx=8, pady=8)
# # #         ctk.CTkButton(actions_bar, text="🌙 Log Dinner", height=32, corner_radius=6, fg_color="#2563eb", hover_color="#1d4ed8", font=ctk.CTkFont(weight="bold"), command=lambda: self.log_meal("Dinner")).pack(side="left", padx=4, pady=8)

# # #         # Tabular Attendance Logs
# # #         self.table_scroll = ctk.CTkScrollableFrame(self.right_container, fg_color="transparent")
# # #         self.table_scroll.pack(fill="both", expand=True, padx=16, pady=(0, 8))

# # #         # Bottom Summary Card
# # #         summary_panel = ctk.CTkFrame(self.right_container, fg_color="#f8fafc", corner_radius=10)
# # #         summary_panel.pack(fill="x", padx=16, pady=(0, 16))

# # #         self.lbl_count = ctk.CTkLabel(summary_panel, text="Total Tiffins: 0", font=ctk.CTkFont(size=13, weight="bold"), text_color="#64748b")
# # #         self.lbl_count.pack(side="left", padx=12, pady=10)

# # #         self.lbl_bill = ctk.CTkLabel(summary_panel, text="Total Payable: ₹0.00", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1b4332")
# # #         self.lbl_bill.pack(side="right", padx=12, pady=10)

# # #     def load_customers(self):
# # #         conn = sqlite3.connect(self.db_path)
# # #         cursor = conn.cursor()
# # #         cursor.execute("SELECT id, customer_name FROM tiffin_subscriptions ORDER BY id DESC")
# # #         subs = cursor.fetchall()
# # #         conn.close()

# # #         self.sub_map = {f"{s[1]} (ID: #{s[0]})": s[0] for s in subs}
# # #         vals = list(self.sub_map.keys()) if subs else ["No Customers Available"]
# # #         self.sub_selector.configure(values=vals)
# # #         if vals:
# # #             self.sub_selector.set(vals[0])
# # #             self.on_customer_selected(vals[0])

# # #     def save_customer(self):
# # #         name = self.name_entry.get().strip()
# # #         phone = self.phone_entry.get().strip()
# # #         address = self.address_entry.get().strip()
# # #         rate_str = self.rate_entry.get().strip()

# # #         if not name or not phone or not rate_str:
# # #             messagebox.showerror("Error", "Name, Phone, and Rate are required.")
# # #             return

# # #         try:
# # #             rate = float(rate_str)
# # #         except ValueError:
# # #             messagebox.showerror("Error", "Enter a valid rate per tiffin.")
# # #             return

# # #         conn = sqlite3.connect(self.db_path)
# # #         cursor = conn.cursor()
# # #         cursor.execute("""
# # #             INSERT INTO tiffin_subscriptions (customer_name, customer_phone, customer_address, category, plan_type, start_date, price, status)
# # #             VALUES (?, ?, ?, 'Veg', 'Per Tiffin', ?, ?, 'Active')
# # #         """, (name, phone, address, datetime.now().strftime("%Y-%m-%d"), rate))
# # #         conn.commit()
# # #         conn.close()

# # #         self.name_entry.delete(0, 'end')
# # #         self.phone_entry.delete(0, 'end')
# # #         self.address_entry.delete(0, 'end')
# # #         self.load_customers()

# # #     def on_customer_selected(self, selected_val):
# # #         self.selected_sub_id = self.sub_map.get(selected_val)
# # #         self.load_logs()

# # #     def log_meal(self, meal_type):
# # #         if not self.selected_sub_id:
# # #             messagebox.showerror("Error", "Select a customer first.")
# # #             return

# # #         today_str = datetime.now().strftime("%Y-%m-%d")
# # #         conn = sqlite3.connect(self.db_path)
# # #         cursor = conn.cursor()
# # #         cursor.execute("INSERT INTO tiffin_logs (subscription_id, log_date, meal_type) VALUES (?, ?, ?)", (self.selected_sub_id, today_str, meal_type))
# # #         conn.commit()
# # #         conn.close()
# # #         self.load_logs()

# # #     def delete_log(self, log_id):
# # #         conn = sqlite3.connect(self.db_path)
# # #         cursor = conn.cursor()
# # #         cursor.execute("DELETE FROM tiffin_logs WHERE id = ?", (log_id,))
# # #         conn.commit()
# # #         conn.close()
# # #         self.load_logs()

# # #     def load_logs(self):
# # #         for w in self.table_scroll.winfo_children():
# # #             w.destroy()

# # #         if not self.selected_sub_id:
# # #             return

# # #         conn = sqlite3.connect(self.db_path)
# # #         cursor = conn.cursor()

# # #         # Get rate
# # #         cursor.execute("SELECT price FROM tiffin_subscriptions WHERE id = ?", (self.selected_sub_id,))
# # #         rate_row = cursor.fetchone()
# # #         rate = rate_row[0] if rate_row else 0.0

# # #         # Get logs
# # #         cursor.execute("SELECT id, log_date, meal_type FROM tiffin_logs WHERE subscription_id = ? ORDER BY id DESC", (self.selected_sub_id,))
# # #         logs = cursor.fetchall()
# # #         conn.close()

# # #         # Render Tabular Logs
# # #         for idx, log in enumerate(logs):
# # #             row_frame = ctk.CTkFrame(self.table_scroll, fg_color="#f8fafc" if idx % 2 == 0 else "#ffffff", corner_radius=6)
# # #             row_frame.pack(fill="x", pady=2)

# # #             ctk.CTkLabel(row_frame, text=log[1], font=ctk.CTkFont(size=12, weight="bold"), text_color="#1e293b", width=120, anchor="w").pack(side="left", padx=10, pady=6)
# # #             ctk.CTkLabel(row_frame, text=f"Meal: {log[2]}", font=ctk.CTkFont(size=12), text_color="#64748b", width=120, anchor="w").pack(side="left", padx=10)
# # #             ctk.CTkLabel(row_frame, text=f"Rate: ₹{rate:.2f}", font=ctk.CTkFont(size=12, weight="bold"), text_color="#16a34a").pack(side="left", padx=10)

# # #             ctk.CTkButton(row_frame, text="Remove", width=60, height=24, corner_radius=4, fg_color="#fee2e2", text_color="#dc2626", hover_color="#fca5a5", command=lambda l_id=log[0]: self.delete_log(l_id)).pack(side="right", padx=10)

# # #         total_count = len(logs)
# # #         total_payable = total_count * rate

# # #         self.lbl_count.configure(text=f"Total Tiffins Consumed: {total_count}")
# # #         self.lbl_bill.configure(text=f"Total Payable Amount: ₹{total_payable:,.2f}")

# # #     def load_subscriptions(self):
# # #         self.load_customers()


# # import customtkinter as ctk
# # from tkinter import messagebox
# # import sqlite3
# # import os
# # import calendar
# # from PIL import Image, ImageEnhance
# # from datetime import datetime
# # import database

# # class TiffinFrame(ctk.CTkFrame):
# #     def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
# #         super().__init__(parent, fg_color="transparent")
# #         self.db_path = db_path
# #         self.logo_path = logo_path
# #         self.selected_sub_id = None
# #         self.current_year = datetime.now().year
# #         self.current_month = datetime.now().month

# #         self.grid_columnconfigure(0, weight=1)
# #         self.grid_rowconfigure(1, weight=1)

# #         self.setup_background()
# #         self.setup_tabs()

# #     def setup_background(self):
# #         if self.logo_path and os.path.exists(self.logo_path):
# #             try:
# #                 bg_img = Image.open(self.logo_path).convert("RGBA")
# #                 alpha = bg_img.split()[3]
# #                 alpha = ImageEnhance.Brightness(alpha).enhance(0.25)
# #                 bg_img.putalpha(alpha)

# #                 ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(420, 420))
# #                 self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
# #                 self.bg_label.place(relx=0.5, rely=0.5, anchor="center")
# #             except Exception as e:
# #                 print("Error setting background:", e)

# #     def setup_tabs(self):
# #         # Top Tab View Container
# #         self.tab_view = ctk.CTkTabview(
# #             self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0",
# #             segmented_button_fg_color="#f8fafc", segmented_button_selected_color="#1b4332",
# #             segmented_button_selected_hover_color="#2d6a4f"
# #         )
# #         self.tab_view.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

# #         self.tab_monthly = self.tab_view.add("Monthly Tiffin")
# #         self.tab_occasional = self.tab_view.add("Occasional Tiffin")

# #         self.setup_monthly_tab()
# #         self.setup_occasional_tab()

# #     # ==========================================
# #     # 📅 TAB 1: MONTHLY TIFFIN (CALENDAR GRID)
# #     # ==========================================
# #     def setup_monthly_tab(self):
# #         self.tab_monthly.grid_columnconfigure(0, weight=2, minsize=300)
# #         self.tab_monthly.grid_columnconfigure(1, weight=3, minsize=500)
# #         self.tab_monthly.grid_rowconfigure(0, weight=1)

# #         # Left Column: Add Customer Form
# #         form_card = ctk.CTkFrame(self.tab_monthly, fg_color="#f8fafc", corner_radius=12, border_width=1, border_color="#e2e8f0")
# #         form_card.grid(row=0, column=0, padx=(0, 10), pady=10, sticky="nsew")

# #         ctk.CTkLabel(form_card, text="Add Monthly Customer", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1e293b").pack(pady=(16, 10), padx=16, anchor="w")

# #         ctk.CTkLabel(form_card, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# #         self.m_name_entry = ctk.CTkEntry(form_card, placeholder_text="Full Name", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.m_name_entry.pack(fill="x", padx=16, pady=(0, 8))

# #         ctk.CTkLabel(form_card, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# #         self.m_phone_entry = ctk.CTkEntry(form_card, placeholder_text="10 digit number", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.m_phone_entry.pack(fill="x", padx=16, pady=(0, 8))

# #         ctk.CTkLabel(form_card, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# #         self.m_address_entry = ctk.CTkEntry(form_card, placeholder_text="Address", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.m_address_entry.pack(fill="x", padx=16, pady=(0, 8))

# #         ctk.CTkLabel(form_card, text="Rate Per Tiffin (₹)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
# #         self.m_rate_entry = ctk.CTkEntry(form_card, placeholder_text="e.g. 80.00", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.m_rate_entry.pack(fill="x", padx=16, pady=(0, 12))
# #         self.m_rate_entry.insert(0, "80.00")

# #         ctk.CTkButton(form_card, text="Save Customer", command=self.save_monthly_customer, height=38, corner_radius=10, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold")).pack(fill="x", padx=16, pady=(8, 12))

# #         # Right Column: Calendar Tracker Container
# #         tracker_card = ctk.CTkFrame(self.tab_monthly, fg_color="transparent")
# #         tracker_card.grid(row=0, column=1, pady=10, sticky="nsew")
# #         tracker_card.grid_columnconfigure(0, weight=1)
# #         tracker_card.grid_rowconfigure(1, weight=1)

# #         # Header bar: Select Customer & Month
# #         header_bar = ctk.CTkFrame(tracker_card, fg_color="#f8fafc", corner_radius=10)
# #         header_bar.grid(row=0, column=0, sticky="ew", pady=(0, 10))

# #         ctk.CTkLabel(header_bar, text="Monthly Attendance Calendar", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1e293b").pack(side="left", padx=12, pady=10)

# #         self.m_customer_selector = ctk.CTkComboBox(header_bar, values=["Select Customer"], height=34, width=220, corner_radius=8, command=self.on_monthly_customer_selected)
# #         self.m_customer_selector.pack(side="right", padx=12, pady=10)

# #         # Scrollable Calendar View
# #         self.calendar_scroll = ctk.CTkScrollableFrame(tracker_card, fg_color="#ffffff", corner_radius=12, border_width=1, border_color="#e2e8f0")
# #         self.calendar_scroll.grid(row=1, column=0, sticky="nsew")

# #         # Bottom Billing Footer
# #         self.m_summary_panel = ctk.CTkFrame(tracker_card, fg_color="#f8fafc", corner_radius=10)
# #         self.m_summary_panel.grid(row=2, column=0, sticky="ew", pady=(10, 0))

# #         self.m_lbl_count = ctk.CTkLabel(self.m_summary_panel, text="Total Tiffins: 0", font=ctk.CTkFont(size=12, weight="bold"), text_color="#64748b")
# #         self.m_lbl_count.pack(side="left", padx=12, pady=10)

# #         self.m_lbl_bill = ctk.CTkLabel(self.m_summary_panel, text="Total Payable Amount: ₹0.00", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1b4332")
# #         self.m_lbl_bill.pack(side="right", padx=12, pady=10)

# #     def load_monthly_customers(self):
# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()
# #         cursor.execute("SELECT id, customer_name FROM tiffin_subscriptions WHERE plan_type='Monthly' ORDER BY id DESC")
# #         subs = cursor.fetchall()
# #         conn.close()

# #         self.monthly_sub_map = {f"{s[1]} (ID: #{s[0]})": s[0] for s in subs}
# #         vals = list(self.monthly_sub_map.keys()) if subs else ["No Monthly Customers"]
# #         self.m_customer_selector.configure(values=vals)
# #         if vals:
# #             self.m_customer_selector.set(vals[0])
# #             self.on_monthly_customer_selected(vals[0])

# #     def save_monthly_customer(self):
# #         name = self.m_name_entry.get().strip()
# #         phone = self.m_phone_entry.get().strip()
# #         address = self.m_address_entry.get().strip()
# #         rate_str = self.m_rate_entry.get().strip()

# #         if not name or not phone or not rate_str:
# #             messagebox.showerror("Error", "Name, Phone, and Rate are required.")
# #             return

# #         try:
# #             rate = float(rate_str)
# #         except ValueError:
# #             messagebox.showerror("Error", "Enter a valid rate per tiffin.")
# #             return

# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()
# #         cursor.execute("""
# #             INSERT INTO tiffin_subscriptions (customer_name, customer_phone, customer_address, category, plan_type, start_date, price, status)
# #             VALUES (?, ?, ?, 'Veg', 'Monthly', ?, ?, 'Active')
# #         """, (name, phone, address, datetime.now().strftime("%Y-%m-%d"), rate))
# #         conn.commit()
# #         conn.close()

# #         self.m_name_entry.delete(0, 'end')
# #         self.m_phone_entry.delete(0, 'end')
# #         self.m_address_entry.delete(0, 'end')
# #         self.load_monthly_customers()

# #     def on_monthly_customer_selected(self, val):
# #         self.selected_sub_id = self.monthly_sub_map.get(val)
# #         self.render_monthly_calendar()

# #     def render_monthly_calendar(self):
# #         for w in self.calendar_scroll.winfo_children():
# #             w.destroy()

# #         if not self.selected_sub_id:
# #             return

# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()

# #         # Fetch Rate
# #         cursor.execute("SELECT price FROM tiffin_subscriptions WHERE id = ?", (self.selected_sub_id,))
# #         rate_row = cursor.fetchone()
# #         rate = rate_row[0] if rate_row else 0.0

# #         # Fetch Attendance Logs for Current Month
# #         start_month_str = f"{self.current_year}-{self.current_month:02d}-01"
# #         cursor.execute("""
# #             SELECT log_date, meal_type FROM tiffin_logs 
# #             WHERE subscription_id = ? AND log_date >= ?
# #         """, (self.selected_sub_id, start_month_str))
# #         logged_meals = cursor.fetchall()
# #         conn.close()

# #         # Build attendance lookup map: {"YYYY-MM-DD": ["Lunch", "Dinner"]}
# #         attendance = {}
# #         for l_date, m_type in logged_meals:
# #             if l_date not in attendance:
# #                 attendance[l_date] = []
# #             attendance[l_date].append(m_type)

# #         # Calendar Headers (Sun, Mon, Tue...)
# #         days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
# #         for col_idx, d_name in enumerate(days):
# #             self.calendar_scroll.grid_columnconfigure(col_idx, weight=1, minsize=80)
# #             lbl = ctk.CTkLabel(self.calendar_scroll, text=d_name, font=ctk.CTkFont(size=12, weight="bold"), text_color="#1b4332")
# #             lbl.grid(row=0, column=col_idx, pady=6)

# #         # Calculate Days in Current Month
# #         cal = calendar.monthcalendar(self.current_year, self.current_month)

# #         total_tiffins_count = 0

# #         for r_idx, week in enumerate(cal):
# #             for c_idx, day_num in enumerate(week):
# #                 if day_num == 0:
# #                     blank_frame = ctk.CTkFrame(self.calendar_scroll, fg_color="transparent")
# #                     blank_frame.grid(row=r_idx + 1, column=c_idx, padx=2, pady=2, sticky="nsew")
# #                     continue

# #                 date_str = f"{self.current_year}-{self.current_month:02d}-{day_num:02d}"
# #                 day_meals = attendance.get(date_str, [])

# #                 # Day Cell Frame
# #                 cell = ctk.CTkFrame(self.calendar_scroll, fg_color="#f8fafc", corner_radius=8, border_width=1, border_color="#e2e8f0")
# #                 cell.grid(row=r_idx + 1, column=c_idx, padx=3, pady=3, sticky="nsew")

# #                 ctk.CTkLabel(cell, text=str(day_num), font=ctk.CTkFont(size=12, weight="bold"), text_color="#1e293b").pack(anchor="w", padx=6, pady=(4, 2))

# #                 # Checkbox Lunch
# #                 has_lunch = "Lunch" in day_meals
# #                 if has_lunch:
# #                     total_tiffins_count += 1
# #                 cb_lunch = ctk.CTkCheckBox(
# #                     cell, text="🍱 Lunch", font=ctk.CTkFont(size=10), checkbox_width=16, checkbox_height=16,
# #                     command=lambda d=date_str: self.toggle_calendar_meal(d, "Lunch")
# #                 )
# #                 cb_lunch.pack(anchor="w", padx=6, pady=2)
# #                 if has_lunch:
# #                     cb_lunch.select()

# #                 # Checkbox Dinner
# #                 has_dinner = "Dinner" in day_meals
# #                 if has_dinner:
# #                     total_tiffins_count += 1
# #                 cb_dinner = ctk.CTkCheckBox(
# #                     cell, text="🌙 Dinner", font=ctk.CTkFont(size=10), checkbox_width=16, checkbox_height=16,
# #                     command=lambda d=date_str: self.toggle_calendar_meal(d, "Dinner")
# #                 )
# #                 cb_dinner.pack(anchor="w", padx=6, pady=(0, 6))
# #                 if has_dinner:
# #                     cb_dinner.select()

# #         # Update Summary
# #         total_bill = total_tiffins_count * rate
# #         self.m_lbl_count.configure(text=f"Total Tiffins Consumed: {total_tiffins_count}")
# #         self.m_lbl_bill.configure(text=f"Total Payable Amount: ₹{total_bill:,.2f}")

# #     def toggle_calendar_meal(self, date_str, meal_type):
# #         if not self.selected_sub_id:
# #             return

# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()

# #         cursor.execute("""
# #             SELECT id FROM tiffin_logs WHERE subscription_id = ? AND log_date = ? AND meal_type = ?
# #         """, (self.selected_sub_id, date_str, meal_type))
# #         row = cursor.fetchone()

# #         if row:
# #             # Delete if exists
# #             cursor.execute("DELETE FROM tiffin_logs WHERE id = ?", (row[0],))
# #         else:
# #             # Insert if not exists
# #             cursor.execute("INSERT INTO tiffin_logs (subscription_id, log_date, meal_type) VALUES (?, ?, ?)", (self.selected_sub_id, date_str, meal_type))

# #         conn.commit()
# #         conn.close()

# #         self.render_monthly_calendar()

# #     # ==========================================
# #     # 🍱 TAB 2: OCCASIONAL TIFFIN (SIMPLE FORM)
# #     # ==========================================
# #     def setup_occasional_tab(self):
# #         self.tab_occasional.grid_columnconfigure(0, weight=1)

# #         card = ctk.CTkFrame(self.tab_occasional, fg_color="#f8fafc", corner_radius=12, border_width=1, border_color="#e2e8f0")
# #         card.pack(fill="both", expand=True, padx=20, pady=20)

# #         ctk.CTkLabel(card, text="Instant Occasional Tiffin Order", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b").pack(pady=(20, 12), padx=20, anchor="w")

# #         ctk.CTkLabel(card, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
# #         self.o_name = ctk.CTkEntry(card, placeholder_text="Full Name", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.o_name.pack(fill="x", padx=20, pady=(0, 10))

# #         ctk.CTkLabel(card, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
# #         self.o_phone = ctk.CTkEntry(card, placeholder_text="Phone", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.o_phone.pack(fill="x", padx=20, pady=(0, 10))

# #         ctk.CTkLabel(card, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
# #         self.o_address = ctk.CTkEntry(card, placeholder_text="Address", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.o_address.pack(fill="x", padx=20, pady=(0, 10))

# #         ctk.CTkLabel(card, text="Tiffin Rate / Amount (₹)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
# #         self.o_amount = ctk.CTkEntry(card, placeholder_text="120.00", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
# #         self.o_amount.pack(fill="x", padx=20, pady=(0, 16))
# #         self.o_amount.insert(0, "120.00")

# #         ctk.CTkButton(card, text="Complete Occasional Tiffin Order", command=self.save_occasional_order, height=42, corner_radius=10, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold")).pack(fill="x", padx=20, pady=(10, 20))

# #     def save_occasional_order(self):
# #         name = self.o_name.get().strip()
# #         phone = self.o_phone.get().strip()
# #         address = self.o_address.get().strip()
# #         amt_str = self.o_amount.get().strip()

# #         if not name or not amt_str:
# #             messagebox.showerror("Error", "Name and Amount are required.")
# #             return

# #         try:
# #             amt = float(amt_str)
# #         except ValueError:
# #             messagebox.showerror("Error", "Enter valid amount.")
# #             return

# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()
# #         cursor.execute("""
# #             INSERT INTO tiffin_subscriptions (customer_name, customer_phone, customer_address, category, plan_type, start_date, price, status)
# #             VALUES (?, ?, ?, 'Veg', 'Occasional', ?, ?, 'Completed')
# #         """, (name, phone, address, datetime.now().strftime("%Y-%m-%d"), amt))
# #         conn.commit()
# #         conn.close()

# #         messagebox.showinfo("Success", f"Occasional order logged for {name} (₹{amt:.2f})!")
# #         self.o_name.delete(0, 'end')
# #         self.o_phone.delete(0, 'end')
# #         self.o_address.delete(0, 'end')

# #     def load_subscriptions(self):
# #         self.load_monthly_customers()


# import customtkinter as ctk
# from tkinter import messagebox
# import sqlite3
# import os
# import calendar
# from PIL import Image, ImageEnhance
# from datetime import datetime
# import database

# class TiffinFrame(ctk.CTkFrame):
#     def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
#         super().__init__(parent, fg_color="transparent")
#         self.db_path = db_path
#         self.logo_path = logo_path
#         self.selected_sub_id = None
        
#         # Dynamically fetch actual current year and month from datetime
#         self.current_year = datetime.now().year
#         self.current_month = datetime.now().month

#         self.grid_columnconfigure(0, weight=1)
#         self.grid_rowconfigure(0, weight=1)

#         self.setup_background()
#         self.setup_tabs()

#     def setup_background(self):
#         if self.logo_path and os.path.exists(self.logo_path):
#             try:
#                 bg_img = Image.open(self.logo_path).convert("RGBA")
#                 alpha = bg_img.split()[3]
#                 alpha = ImageEnhance.Brightness(alpha).enhance(0.25)
#                 bg_img.putalpha(alpha)

#                 ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(420, 420))
#                 self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
#                 self.bg_label.place(relx=0.5, rely=0.5, anchor="center")
#             except Exception as e:
#                 print("Error setting background:", e)

#     def setup_tabs(self):
#         self.tab_view = ctk.CTkTabview(
#             self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0",
#             segmented_button_fg_color="#f8fafc", segmented_button_selected_color="#1b4332",
#             segmented_button_selected_hover_color="#2d6a4f"
#         )
#         self.tab_view.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

#         self.tab_monthly = self.tab_view.add("Monthly Tiffin")
#         self.tab_occasional = self.tab_view.add("Occasional Tiffin")

#         self.setup_monthly_tab()
#         self.setup_occasional_tab()

#     # ==========================================
#     # 📅 TAB 1: MONTHLY TIFFIN (DYNAMIC CALENDAR)
#     # ==========================================
#     def setup_monthly_tab(self):
#         self.tab_monthly.grid_columnconfigure(0, weight=2, minsize=300)
#         self.tab_monthly.grid_columnconfigure(1, weight=3, minsize=500)
#         self.tab_monthly.grid_rowconfigure(0, weight=1)

#         # Left Column: Add Customer Form
#         form_card = ctk.CTkFrame(self.tab_monthly, fg_color="#f8fafc", corner_radius=12, border_width=1, border_color="#e2e8f0")
#         form_card.grid(row=0, column=0, padx=(0, 10), pady=10, sticky="nsew")

#         ctk.CTkLabel(form_card, text="Add Monthly Customer", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1e293b").pack(pady=(16, 10), padx=16, anchor="w")

#         ctk.CTkLabel(form_card, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
#         self.m_name_entry = ctk.CTkEntry(form_card, placeholder_text="Full Name", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.m_name_entry.pack(fill="x", padx=16, pady=(0, 8))

#         ctk.CTkLabel(form_card, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
#         self.m_phone_entry = ctk.CTkEntry(form_card, placeholder_text="10 digit number", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.m_phone_entry.pack(fill="x", padx=16, pady=(0, 8))

#         ctk.CTkLabel(form_card, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
#         self.m_address_entry = ctk.CTkEntry(form_card, placeholder_text="Address", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.m_address_entry.pack(fill="x", padx=16, pady=(0, 8))

#         ctk.CTkLabel(form_card, text="Rate Per Tiffin (₹)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
#         self.m_rate_entry = ctk.CTkEntry(form_card, placeholder_text="e.g. 80.00", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.m_rate_entry.pack(fill="x", padx=16, pady=(0, 12))
#         self.m_rate_entry.insert(0, "80.00")

#         ctk.CTkButton(form_card, text="Save Customer", command=self.save_monthly_customer, height=38, corner_radius=10, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold")).pack(fill="x", padx=16, pady=(8, 12))

#         # Right Column: Calendar Tracker Container
#         tracker_card = ctk.CTkFrame(self.tab_monthly, fg_color="transparent")
#         tracker_card.grid(row=0, column=1, pady=10, sticky="nsew")
#         tracker_card.grid_columnconfigure(0, weight=1)
#         tracker_card.grid_rowconfigure(1, weight=1)

#         # Header bar: Actual Month/Year Title & Customer Selector
#         header_bar = ctk.CTkFrame(tracker_card, fg_color="#f8fafc", corner_radius=10)
#         header_bar.grid(row=0, column=0, sticky="ew", pady=(0, 10))

#         actual_month_title = datetime.now().strftime("%B %Y")
#         self.calendar_header_lbl = ctk.CTkLabel(header_bar, text=f"📅 Attendance - {actual_month_title}", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1e293b")
#         self.calendar_header_lbl.pack(side="left", padx=12, pady=10)

#         self.m_customer_selector = ctk.CTkComboBox(header_bar, values=["Select Customer"], height=34, width=220, corner_radius=8, command=self.on_monthly_customer_selected)
#         self.m_customer_selector.pack(side="right", padx=12, pady=10)

#         # Scrollable Calendar View
#         self.calendar_scroll = ctk.CTkScrollableFrame(tracker_card, fg_color="#ffffff", corner_radius=12, border_width=1, border_color="#e2e8f0")
#         self.calendar_scroll.grid(row=1, column=0, sticky="nsew")

#         # Bottom Billing Footer
#         self.m_summary_panel = ctk.CTkFrame(tracker_card, fg_color="#f8fafc", corner_radius=10)
#         self.m_summary_panel.grid(row=2, column=0, sticky="ew", pady=(10, 0))

#         self.m_lbl_count = ctk.CTkLabel(self.m_summary_panel, text="Total Tiffins: 0", font=ctk.CTkFont(size=12, weight="bold"), text_color="#64748b")
#         self.m_lbl_count.pack(side="left", padx=12, pady=10)

#         self.m_lbl_bill = ctk.CTkLabel(self.m_summary_panel, text="Total Payable Amount: ₹0.00", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1b4332")
#         self.m_lbl_bill.pack(side="right", padx=12, pady=10)

#     def load_monthly_customers(self):
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#         cursor.execute("SELECT id, customer_name FROM tiffin_subscriptions WHERE plan_type='Monthly' ORDER BY id DESC")
#         subs = cursor.fetchall()
#         conn.close()

#         self.monthly_sub_map = {f"{s[1]} (ID: #{s[0]})": s[0] for s in subs}
#         vals = list(self.monthly_sub_map.keys()) if subs else ["No Monthly Customers"]
#         self.m_customer_selector.configure(values=vals)
#         if vals:
#             self.m_customer_selector.set(vals[0])
#             self.on_monthly_customer_selected(vals[0])

#     def save_monthly_customer(self):
#         name = self.m_name_entry.get().strip()
#         phone = self.m_phone_entry.get().strip()
#         address = self.m_address_entry.get().strip()
#         rate_str = self.m_rate_entry.get().strip()

#         if not name or not phone or not rate_str:
#             messagebox.showerror("Error", "Name, Phone, and Rate are required.")
#             return

#         try:
#             rate = float(rate_str)
#         except ValueError:
#             messagebox.showerror("Error", "Enter a valid rate per tiffin.")
#             return

#         # Use actual current date via datetime.now()
#         start_date_today = datetime.now().strftime("%Y-%m-%d")

#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#         cursor.execute("""
#             INSERT INTO tiffin_subscriptions (customer_name, customer_phone, customer_address, category, plan_type, start_date, price, status)
#             VALUES (?, ?, ?, 'Veg', 'Monthly', ?, ?, 'Active')
#         """, (name, phone, address, start_date_today, rate))
#         conn.commit()
#         conn.close()

#         self.m_name_entry.delete(0, 'end')
#         self.m_phone_entry.delete(0, 'end')
#         self.m_address_entry.delete(0, 'end')
#         self.load_monthly_customers()

#     def on_monthly_customer_selected(self, val):
#         self.selected_sub_id = self.monthly_sub_map.get(val)
#         self.render_monthly_calendar()

#     def render_monthly_calendar(self):
#         for w in self.calendar_scroll.winfo_children():
#             w.destroy()

#         if not self.selected_sub_id:
#             return

#         # Fetch actual month & year
#         self.current_year = datetime.now().year
#         self.current_month = datetime.now().month

#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()

#         # Fetch Rate
#         cursor.execute("SELECT price FROM tiffin_subscriptions WHERE id = ?", (self.selected_sub_id,))
#         rate_row = cursor.fetchone()
#         rate = rate_row[0] if rate_row else 0.0

#         # Fetch Attendance Logs for Actual Current Month
#         start_month_str = f"{self.current_year}-{self.current_month:02d}-01"
#         cursor.execute("""
#             SELECT log_date, meal_type FROM tiffin_logs 
#             WHERE subscription_id = ? AND log_date >= ?
#         """, (self.selected_sub_id, start_month_str))
#         logged_meals = cursor.fetchall()
#         conn.close()

#         # Build attendance lookup map: {"YYYY-MM-DD": ["Lunch", "Dinner"]}
#         attendance = {}
#         for l_date, m_type in logged_meals:
#             if l_date not in attendance:
#                 attendance[l_date] = []
#             attendance[l_date].append(m_type)

#         # Days Header
#         days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
#         for col_idx, d_name in enumerate(days):
#             self.calendar_scroll.grid_columnconfigure(col_idx, weight=1, minsize=80)
#             lbl = ctk.CTkLabel(self.calendar_scroll, text=d_name, font=ctk.CTkFont(size=12, weight="bold"), text_color="#1b4332")
#             lbl.grid(row=0, column=col_idx, pady=6)

#         # Calculate Days in Current Month
#         cal = calendar.monthcalendar(self.current_year, self.current_month)
#         today_num = datetime.now().day

#         total_tiffins_count = 0

#         for r_idx, week in enumerate(cal):
#             for c_idx, day_num in enumerate(week):
#                 if day_num == 0:
#                     blank_frame = ctk.CTkFrame(self.calendar_scroll, fg_color="transparent")
#                     blank_frame.grid(row=r_idx + 1, column=c_idx, padx=2, pady=2, sticky="nsew")
#                     continue

#                 date_str = f"{self.current_year}-{self.current_month:02d}-{day_num:02d}"
#                 day_meals = attendance.get(date_str, [])

#                 # Highlight today's date border
#                 is_today = (day_num == today_num)
#                 border_clr = "#1b4332" if is_today else "#e2e8f0"
#                 bg_clr = "#e8f5e9" if is_today else "#f8fafc"

#                 cell = ctk.CTkFrame(self.calendar_scroll, fg_color=bg_clr, corner_radius=8, border_width=2 if is_today else 1, border_color=border_clr)
#                 cell.grid(row=r_idx + 1, column=c_idx, padx=3, pady=3, sticky="nsew")

#                 lbl_text = f"{day_num} (Today)" if is_today else str(day_num)
#                 ctk.CTkLabel(cell, text=lbl_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#1b4332" if is_today else "#1e293b").pack(anchor="w", padx=6, pady=(4, 2))

#                 # Checkbox Lunch
#                 has_lunch = "Lunch" in day_meals
#                 if has_lunch:
#                     total_tiffins_count += 1
#                 cb_lunch = ctk.CTkCheckBox(
#                     cell, text="🍱 Lunch", font=ctk.CTkFont(size=10), checkbox_width=16, checkbox_height=16,
#                     command=lambda d=date_str: self.toggle_calendar_meal(d, "Lunch")
#                 )
#                 cb_lunch.pack(anchor="w", padx=6, pady=2)
#                 if has_lunch:
#                     cb_lunch.select()

#                 # Checkbox Dinner
#                 has_dinner = "Dinner" in day_meals
#                 if has_dinner:
#                     total_tiffins_count += 1
#                 cb_dinner = ctk.CTkCheckBox(
#                     cell, text="🌙 Dinner", font=ctk.CTkFont(size=10), checkbox_width=16, checkbox_height=16,
#                     command=lambda d=date_str: self.toggle_calendar_meal(d, "Dinner")
#                 )
#                 cb_dinner.pack(anchor="w", padx=6, pady=(0, 6))
#                 if has_dinner:
#                     cb_dinner.select()

#         # Update Summary
#         total_bill = total_tiffins_count * rate
#         self.m_lbl_count.configure(text=f"Total Tiffins Consumed: {total_tiffins_count}")
#         self.m_lbl_bill.configure(text=f"Total Payable Amount: ₹{total_bill:,.2f}")

#     def toggle_calendar_meal(self, date_str, meal_type):
#         if not self.selected_sub_id:
#             return

#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()

#         cursor.execute("""
#             SELECT id FROM tiffin_logs WHERE subscription_id = ? AND log_date = ? AND meal_type = ?
#         """, (self.selected_sub_id, date_str, meal_type))
#         row = cursor.fetchone()

#         if row:
#             cursor.execute("DELETE FROM tiffin_logs WHERE id = ?", (row[0],))
#         else:
#             cursor.execute("INSERT INTO tiffin_logs (subscription_id, log_date, meal_type) VALUES (?, ?, ?)", (self.selected_sub_id, date_str, meal_type))

#         conn.commit()
#         conn.close()

#         self.render_monthly_calendar()

#     # ==========================================
#     # 🍱 TAB 2: OCCASIONAL TIFFIN
#     # ==========================================
#     def setup_occasional_tab(self):
#         self.tab_occasional.grid_columnconfigure(0, weight=1)

#         card = ctk.CTkFrame(self.tab_occasional, fg_color="#f8fafc", corner_radius=12, border_width=1, border_color="#e2e8f0")
#         card.pack(fill="both", expand=True, padx=20, pady=20)

#         ctk.CTkLabel(card, text="Instant Occasional Tiffin Order", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b").pack(pady=(20, 12), padx=20, anchor="w")

#         ctk.CTkLabel(card, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
#         self.o_name = ctk.CTkEntry(card, placeholder_text="Full Name", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.o_name.pack(fill="x", padx=20, pady=(0, 10))

#         ctk.CTkLabel(card, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
#         self.o_phone = ctk.CTkEntry(card, placeholder_text="Phone", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.o_phone.pack(fill="x", padx=20, pady=(0, 10))

#         ctk.CTkLabel(card, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
#         self.o_address = ctk.CTkEntry(card, placeholder_text="Address", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.o_address.pack(fill="x", padx=20, pady=(0, 10))

#         ctk.CTkLabel(card, text="Tiffin Rate / Amount (₹)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
#         self.o_amount = ctk.CTkEntry(card, placeholder_text="120.00", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
#         self.o_amount.pack(fill="x", padx=20, pady=(0, 16))
#         self.o_amount.insert(0, "120.00")

#         ctk.CTkButton(card, text="Complete Occasional Tiffin Order", command=self.save_occasional_order, height=42, corner_radius=10, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold")).pack(fill="x", padx=20, pady=(10, 20))

#     def save_occasional_order(self):
#         name = self.o_name.get().strip()
#         phone = self.o_phone.get().strip()
#         address = self.o_address.get().strip()
#         amt_str = self.o_amount.get().strip()

#         if not name or not amt_str:
#             messagebox.showerror("Error", "Name and Amount are required.")
#             return

#         try:
#             amt = float(amt_str)
#         except ValueError:
#             messagebox.showerror("Error", "Enter valid amount.")
#             return

#         # Dynamic today's date via datetime
#         today_date = datetime.now().strftime("%Y-%m-%d")

#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()
#         cursor.execute("""
#             INSERT INTO tiffin_subscriptions (customer_name, customer_phone, customer_address, category, plan_type, start_date, price, status)
#             VALUES (?, ?, ?, 'Veg', 'Occasional', ?, ?, 'Completed')
#         """, (name, phone, address, today_date, amt))
#         conn.commit()
#         conn.close()

#         messagebox.showinfo("Success", f"Occasional order logged for {name} (₹{amt:.2f})!")
#         self.o_name.delete(0, 'end')
#         self.o_phone.delete(0, 'end')
#         self.o_address.delete(0, 'end')

#     def load_subscriptions(self):
#         self.load_monthly_customers()


import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import os
import calendar
from PIL import Image, ImageEnhance
from datetime import datetime
import database

class TiffinFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path
        self.logo_path = logo_path
        self.selected_sub_id = None
        
        # Dynamically fetch actual current year and month from datetime
        self.current_year = datetime.now().year
        self.current_month = datetime.now().month

        # In-memory dictionary to track current month's meal quantities
        # Key: (date_str, meal_type), Value: quantity (int)
        self.month_attendance = {}
        self.current_rate = 0.0

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.setup_background()
        self.setup_tabs()

    def setup_background(self):
        if self.logo_path and os.path.exists(self.logo_path):
            try:
                bg_img = Image.open(self.logo_path).convert("RGBA")
                alpha = bg_img.split()[3]
                alpha = ImageEnhance.Brightness(alpha).enhance(0.25)
                bg_img.putalpha(alpha)

                ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(420, 420))
                self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
                self.bg_label.place(relx=0.5, rely=0.5, anchor="center")
            except Exception as e:
                print("Error setting background:", e)

    def setup_tabs(self):
        self.tab_view = ctk.CTkTabview(
            self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0",
            segmented_button_fg_color="#f8fafc", segmented_button_selected_color="#1b4332",
            segmented_button_selected_hover_color="#2d6a4f"
        )
        self.tab_view.grid(row=0, column=0, sticky="nsew", padx=4, pady=4)

        self.tab_monthly = self.tab_view.add("Monthly Tiffin")
        self.tab_occasional = self.tab_view.add("Occasional Tiffin")

        self.setup_monthly_tab()
        self.setup_occasional_tab()

    # ==========================================
    # 📅 TAB 1: MONTHLY TIFFIN (CALENDAR GRID)
    # ==========================================
    def setup_monthly_tab(self):
        self.tab_monthly.grid_columnconfigure(0, weight=2, minsize=280)
        self.tab_monthly.grid_columnconfigure(1, weight=4, minsize=520)
        self.tab_monthly.grid_rowconfigure(0, weight=1)

        # Left Column: Add Customer Form
        form_card = ctk.CTkFrame(self.tab_monthly, fg_color="#f8fafc", corner_radius=12, border_width=1, border_color="#e2e8f0")
        form_card.grid(row=0, column=0, padx=(0, 10), pady=10, sticky="nsew")

        ctk.CTkLabel(form_card, text="Add Monthly Customer", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1e293b").pack(pady=(16, 10), padx=16, anchor="w")

        ctk.CTkLabel(form_card, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
        self.m_name_entry = ctk.CTkEntry(form_card, placeholder_text="Full Name", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.m_name_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(form_card, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
        self.m_phone_entry = ctk.CTkEntry(form_card, placeholder_text="10 digit number", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.m_phone_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(form_card, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
        self.m_address_entry = ctk.CTkEntry(form_card, placeholder_text="Address", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.m_address_entry.pack(fill="x", padx=16, pady=(0, 8))

        ctk.CTkLabel(form_card, text="Rate Per Tiffin (₹)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=16, pady=(4, 2))
        self.m_rate_entry = ctk.CTkEntry(form_card, placeholder_text="e.g. 80.00", height=36, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.m_rate_entry.pack(fill="x", padx=16, pady=(0, 12))
        self.m_rate_entry.insert(0, "80.00")

        ctk.CTkButton(form_card, text="Save Customer", command=self.save_monthly_customer, height=38, corner_radius=10, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold")).pack(fill="x", padx=16, pady=(8, 12))

        # Right Column: Calendar Tracker Container
        tracker_card = ctk.CTkFrame(self.tab_monthly, fg_color="transparent")
        tracker_card.grid(row=0, column=1, pady=10, sticky="nsew")
        tracker_card.grid_columnconfigure(0, weight=1)
        tracker_card.grid_rowconfigure(1, weight=1)

        # Header bar: Month/Year Title & Customer Selector
        header_bar = ctk.CTkFrame(tracker_card, fg_color="#f8fafc", corner_radius=10)
        header_bar.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        actual_month_title = datetime.now().strftime("%B %Y")
        self.calendar_header_lbl = ctk.CTkLabel(header_bar, text=f"📅 Attendance - {actual_month_title}", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1e293b")
        self.calendar_header_lbl.pack(side="left", padx=12, pady=10)

        self.m_customer_selector = ctk.CTkComboBox(header_bar, values=["Select Customer"], height=34, width=220, corner_radius=8, command=self.on_monthly_customer_selected)
        self.m_customer_selector.pack(side="right", padx=12, pady=10)

        # Scrollable Calendar View
        self.calendar_scroll = ctk.CTkScrollableFrame(tracker_card, fg_color="#ffffff", corner_radius=12, border_width=1, border_color="#e2e8f0")
        self.calendar_scroll.grid(row=1, column=0, sticky="nsew")

        # Bottom Billing Footer
        self.m_summary_panel = ctk.CTkFrame(tracker_card, fg_color="#f8fafc", corner_radius=10)
        self.m_summary_panel.grid(row=2, column=0, sticky="ew", pady=(10, 0))

        self.m_lbl_count = ctk.CTkLabel(self.m_summary_panel, text="Total Tiffins: 0", font=ctk.CTkFont(size=12, weight="bold"), text_color="#64748b")
        self.m_lbl_count.pack(side="left", padx=12, pady=10)

        self.m_lbl_bill = ctk.CTkLabel(self.m_summary_panel, text="Total Payable Amount: ₹0.00", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1b4332")
        self.m_lbl_bill.pack(side="right", padx=12, pady=10)

    def load_monthly_customers(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, customer_name FROM tiffin_subscriptions WHERE plan_type='Monthly' ORDER BY id DESC")
        subs = cursor.fetchall()
        conn.close()

        self.monthly_sub_map = {f"{s[1]} (ID: #{s[0]})": s[0] for s in subs}
        vals = list(self.monthly_sub_map.keys()) if subs else ["No Monthly Customers"]
        self.m_customer_selector.configure(values=vals)
        if vals:
            self.m_customer_selector.set(vals[0])
            self.on_monthly_customer_selected(vals[0])

    def save_monthly_customer(self):
        name = self.m_name_entry.get().strip()
        phone = self.m_phone_entry.get().strip()
        address = self.m_address_entry.get().strip()
        rate_str = self.m_rate_entry.get().strip()

        if not name or not phone or not rate_str:
            messagebox.showerror("Error", "Name, Phone, and Rate are required.")
            return

        try:
            rate = float(rate_str)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid rate per tiffin.")
            return

        start_date_today = datetime.now().strftime("%Y-%m-%d")

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        new_sub_id = database.new_id()
        cursor.execute("""
            INSERT INTO tiffin_subscriptions (id, customer_name, customer_phone, customer_address, category, plan_type, start_date, price, status)
            VALUES (?, ?, ?, ?, 'Veg', 'Monthly', ?, ?, 'Active')
        """, (new_sub_id, name, phone, address, start_date_today, rate))
        database.record_change(cursor, 'tiffin_subscriptions', new_sub_id, 'INSERT', database.row_as_dict(cursor, 'tiffin_subscriptions', new_sub_id))
        conn.commit()
        conn.close()

        self.m_name_entry.delete(0, 'end')
        self.m_phone_entry.delete(0, 'end')
        self.m_address_entry.delete(0, 'end')
        self.load_monthly_customers()

    def on_monthly_customer_selected(self, val):
        self.selected_sub_id = self.monthly_sub_map.get(val)
        self.render_monthly_calendar()

    # def render_monthly_calendar(self):
    #     for w in self.calendar_scroll.winfo_children():
    #         w.destroy()

    #     if not self.selected_sub_id:
    #         return

    #     self.current_year = datetime.now().year
    #     self.current_month = datetime.now().month

    #     conn = sqlite3.connect(self.db_path)
    #     cursor = conn.cursor()

    #     # Fetch Rate
    #     cursor.execute("SELECT price FROM tiffin_subscriptions WHERE id = ?", (self.selected_sub_id,))
    #     rate_row = cursor.fetchone()
    #     self.current_rate = rate_row[0] if rate_row else 0.0

    #     # Fetch Attendance Logs for Actual Current Month
    #     start_month_str = f"{self.current_year}-{self.current_month:02d}-01"
    #     cursor.execute("""
    #         SELECT log_date, meal_type, SUM(quantity) FROM tiffin_logs 
    #         WHERE subscription_id = ? AND log_date >= ?
    #         GROUP BY log_date, meal_type
    #     """, (self.selected_sub_id, start_month_str))
    #     logged_meals = cursor.fetchall()
    #     conn.close()

    #     # Populate attendance map: {(date_str, meal_type): quantity}
    #     self.month_attendance = {}
    #     for l_date, m_type, qty in logged_meals:
    #         self.month_attendance[(l_date, m_type)] = qty if qty else 0

    #     # Days Header
    #     days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
    #     for col_idx, d_name in enumerate(days):
    #         self.calendar_scroll.grid_columnconfigure(col_idx, weight=1, minsize=90)
    #         lbl = ctk.CTkLabel(self.calendar_scroll, text=d_name, font=ctk.CTkFont(size=12, weight="bold"), text_color="#1b4332")
    #         lbl.grid(row=0, column=col_idx, pady=6)

    #     cal = calendar.monthcalendar(self.current_year, self.current_month)
    #     today_num = datetime.now().day

    #     for r_idx, week in enumerate(cal):
    #         for c_idx, day_num in enumerate(week):
    #             if day_num == 0:
    #                 blank_frame = ctk.CTkFrame(self.calendar_scroll, fg_color="transparent")
    #                 blank_frame.grid(row=r_idx + 1, column=c_idx, padx=2, pady=2, sticky="nsew")
    #                 continue

    #             date_str = f"{self.current_year}-{self.current_month:02d}-{day_num:02d}"

    #             is_today = (day_num == today_num)
    #             border_clr = "#1b4332" if is_today else "#e2e8f0"
    #             bg_clr = "#e8f5e9" if is_today else "#f8fafc"

    #             cell = ctk.CTkFrame(self.calendar_scroll, fg_color=bg_clr, corner_radius=8, border_width=2 if is_today else 1, border_color=border_clr)
    #             cell.grid(row=r_idx + 1, column=c_idx, padx=3, pady=3, sticky="nsew")

    #             lbl_text = f"{day_num} (Today)" if is_today else str(day_num)
    #             ctk.CTkLabel(cell, text=lbl_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#1b4332" if is_today else "#1e293b").pack(anchor="w", padx=6, pady=(4, 2))

    #             # Quantity Controls for Lunch
    #             self.create_meal_counter_row(cell, date_str, "Lunch", "🍱 Lunch")

    #             # Quantity Controls for Dinner
    #             self.create_meal_counter_row(cell, date_str, "Dinner", "🌙 Dinner")

    #     self.update_totals_display()

    def render_monthly_calendar(self):
        for w in self.calendar_scroll.winfo_children():
            w.destroy()

        if not self.selected_sub_id:
            return

        self.current_year = datetime.now().year
        self.current_month = datetime.now().month

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Fetch Rate
        cursor.execute("SELECT price FROM tiffin_subscriptions WHERE id = ?", (self.selected_sub_id,))
        rate_row = cursor.fetchone()
        self.current_rate = rate_row[0] if rate_row else 0.0

        # Fetch Attendance Logs for Actual Current Month
        start_month_str = f"{self.current_year}-{self.current_month:02d}-01"
        cursor.execute("""
            SELECT log_date, meal_type, SUM(quantity) FROM tiffin_logs
            WHERE subscription_id = ? AND log_date >= ? AND deleted_at IS NULL
            GROUP BY log_date, meal_type
        """, (self.selected_sub_id, start_month_str))
        logged_meals = cursor.fetchall()
        conn.close()

        # Populate attendance map: {(date_str, meal_type): quantity}
        self.month_attendance = {}
        for l_date, m_type, qty in logged_meals:
            self.month_attendance[(l_date, m_type)] = qty if qty else 0

        # Days Header
        days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
        for col_idx, d_name in enumerate(days):
            self.calendar_scroll.grid_columnconfigure(col_idx, weight=1, minsize=90)
            lbl = ctk.CTkLabel(self.calendar_scroll, text=d_name, font=ctk.CTkFont(size=12, weight="bold"), text_color="#1b4332")
            lbl.grid(row=0, column=col_idx, pady=6)

        # FIX: Ensure calendar grid starts on SUNDAY (0) to match the column headers
        calendar.setfirstweekday(calendar.SUNDAY)
        cal = calendar.monthcalendar(self.current_year, self.current_month)
        today_num = datetime.now().day

        for r_idx, week in enumerate(cal):
            for c_idx, day_num in enumerate(week):
                if day_num == 0:
                    blank_frame = ctk.CTkFrame(self.calendar_scroll, fg_color="transparent")
                    blank_frame.grid(row=r_idx + 1, column=c_idx, padx=2, pady=2, sticky="nsew")
                    continue

                date_str = f"{self.current_year}-{self.current_month:02d}-{day_num:02d}"

                is_today = (day_num == today_num)
                border_clr = "#1b4332" if is_today else "#e2e8f0"
                bg_clr = "#e8f5e9" if is_today else "#f8fafc"

                cell = ctk.CTkFrame(self.calendar_scroll, fg_color=bg_clr, corner_radius=8, border_width=2 if is_today else 1, border_color=border_clr)
                cell.grid(row=r_idx + 1, column=c_idx, padx=3, pady=3, sticky="nsew")

                lbl_text = f"{day_num} (Today)" if is_today else str(day_num)
                ctk.CTkLabel(cell, text=lbl_text, font=ctk.CTkFont(size=11, weight="bold"), text_color="#1b4332" if is_today else "#1e293b").pack(anchor="w", padx=6, pady=(4, 2))

                # Quantity Controls for Lunch
                self.create_meal_counter_row(cell, date_str, "Lunch", "🍱 Lunch")

                # Quantity Controls for Dinner
                self.create_meal_counter_row(cell, date_str, "Dinner", "🌙 Dinner")

        self.update_totals_display()

    def create_meal_counter_row(self, parent, date_str, meal_type, display_label):
        row_frame = ctk.CTkFrame(parent, fg_color="transparent")
        row_frame.pack(fill="x", padx=4, pady=2)

        ctk.CTkLabel(row_frame, text=display_label, font=ctk.CTkFont(size=10, weight="bold"), text_color="#334155").pack(side="left", padx=(2, 4))

        qty_val = self.month_attendance.get((date_str, meal_type), 0)

        # Minus Button
        btn_minus = ctk.CTkButton(
            row_frame, text="-", width=18, height=18, corner_radius=4,
            fg_color="#fee2e2", text_color="#dc2626", hover_color="#fca5a5",
            font=ctk.CTkFont(size=11, weight="bold")
        )
        btn_minus.pack(side="right", padx=1)

        # Qty Label
        lbl_qty = ctk.CTkLabel(row_frame, text=str(qty_val), font=ctk.CTkFont(size=10, weight="bold"), width=16, text_color="#1b4332" if qty_val > 0 else "#64748b")
        lbl_qty.pack(side="right", padx=1)

        # Plus Button
        btn_plus = ctk.CTkButton(
            row_frame, text="+", width=18, height=18, corner_radius=4,
            fg_color="#dcfce7", text_color="#16a34a", hover_color="#86efac",
            font=ctk.CTkFont(size=11, weight="bold")
        )
        btn_plus.pack(side="right", padx=1)

        # Bind button commands for INSTANT in-place updates
        btn_plus.configure(command=lambda: self.adjust_meal_qty(date_str, meal_type, 1, lbl_qty))
        btn_minus.configure(command=lambda: self.adjust_meal_qty(date_str, meal_type, -1, lbl_qty))

    def adjust_meal_qty(self, date_str, meal_type, delta, qty_label):
        if not self.selected_sub_id:
            return

        current_qty = self.month_attendance.get((date_str, meal_type), 0)
        new_qty = max(0, current_qty + delta)

        if new_qty == current_qty:
            return

        # 1. Update local state
        self.month_attendance[(date_str, meal_type)] = new_qty

        # 2. Update widget label INSTANTLY (without reloading calendar grid)
        qty_label.configure(text=str(new_qty), text_color="#1b4332" if new_qty > 0 else "#64748b")

        # 3. Update Database in background
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id FROM tiffin_logs
            WHERE subscription_id = ? AND log_date = ? AND meal_type = ? AND deleted_at IS NULL
        """, (self.selected_sub_id, date_str, meal_type))
        row = cursor.fetchone()

        if new_qty == 0:
            if row:
                now = database.now_iso()
                cursor.execute("UPDATE tiffin_logs SET deleted_at = ?, updated_at = ? WHERE id = ?", (now, now, row[0]))
                database.record_change(cursor, 'tiffin_logs', row[0], 'DELETE', database.row_as_dict(cursor, 'tiffin_logs', row[0]))
        else:
            if row:
                cursor.execute("UPDATE tiffin_logs SET quantity = ? WHERE id = ?", (new_qty, row[0]))
                database.record_change(cursor, 'tiffin_logs', row[0], 'UPDATE', database.row_as_dict(cursor, 'tiffin_logs', row[0]))
            else:
                new_log_id = database.new_id()
                cursor.execute("""
                    INSERT INTO tiffin_logs (id, subscription_id, log_date, meal_type, quantity)
                    VALUES (?, ?, ?, ?, ?)
                """, (new_log_id, self.selected_sub_id, date_str, meal_type, new_qty))
                database.record_change(cursor, 'tiffin_logs', new_log_id, 'INSERT', database.row_as_dict(cursor, 'tiffin_logs', new_log_id))

        conn.commit()
        conn.close()

        # 4. Update Summary Totals INSTANTLY
        self.update_totals_display()

    def update_totals_display(self):
        total_tiffins = sum(self.month_attendance.values())
        total_bill = total_tiffins * self.current_rate

        self.m_lbl_count.configure(text=f"Total Tiffins Consumed: {total_tiffins}")
        self.m_lbl_bill.configure(text=f"Total Payable Amount: ₹{total_bill:,.2f}")

    # ==========================================
    # 🍱 TAB 2: OCCASIONAL TIFFIN
    # ==========================================
    def setup_occasional_tab(self):
        self.tab_occasional.grid_columnconfigure(0, weight=1)

        card = ctk.CTkFrame(self.tab_occasional, fg_color="#f8fafc", corner_radius=12, border_width=1, border_color="#e2e8f0")
        card.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(card, text="Instant Occasional Tiffin Order", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b").pack(pady=(20, 12), padx=20, anchor="w")

        ctk.CTkLabel(card, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
        self.o_name = ctk.CTkEntry(card, placeholder_text="Full Name", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.o_name.pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(card, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
        self.o_phone = ctk.CTkEntry(card, placeholder_text="Phone", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.o_phone.pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(card, text="Delivery Address", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
        self.o_address = ctk.CTkEntry(card, placeholder_text="Address", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.o_address.pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(card, text="Tiffin Rate / Amount (₹)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
        self.o_amount = ctk.CTkEntry(card, placeholder_text="120.00", height=38, corner_radius=8, fg_color="#ffffff", border_color="#cbd5e1")
        self.o_amount.pack(fill="x", padx=20, pady=(0, 16))
        self.o_amount.insert(0, "120.00")

        ctk.CTkButton(card, text="Complete Occasional Tiffin Order", command=self.save_occasional_order, height=42, corner_radius=10, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold")).pack(fill="x", padx=20, pady=(10, 20))

    def save_occasional_order(self):
        name = self.o_name.get().strip()
        phone = self.o_phone.get().strip()
        address = self.o_address.get().strip()
        amt_str = self.o_amount.get().strip()

        if not name or not amt_str:
            messagebox.showerror("Error", "Name and Amount are required.")
            return

        try:
            amt = float(amt_str)
        except ValueError:
            messagebox.showerror("Error", "Enter valid amount.")
            return

        today_date = datetime.now().strftime("%Y-%m-%d")

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        new_sub_id = database.new_id()
        cursor.execute("""
            INSERT INTO tiffin_subscriptions (id, customer_name, customer_phone, customer_address, category, plan_type, start_date, price, status)
            VALUES (?, ?, ?, ?, 'Veg', 'Occasional', ?, ?, 'Completed')
        """, (new_sub_id, name, phone, address, today_date, amt))
        database.record_change(cursor, 'tiffin_subscriptions', new_sub_id, 'INSERT', database.row_as_dict(cursor, 'tiffin_subscriptions', new_sub_id))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", f"Occasional order logged for {name} (₹{amt:.2f})!")
        self.o_name.delete(0, 'end')
        self.o_phone.delete(0, 'end')
        self.o_address.delete(0, 'end')

    def load_subscriptions(self):
        self.load_monthly_customers()