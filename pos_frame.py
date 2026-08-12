# # import customtkinter as ctk
# # from tkinter import messagebox
# # import sqlite3
# # import os
# # from PIL import Image
# # from datetime import datetime
# # import database

# # class POSFrame(ctk.CTkFrame):
# #     def __init__(self, parent, db_path=database.DB_PATH):
# #         super().__init__(parent, fg_color="transparent")
# #         self.db_path = db_path
# #         self.cart = []
# #         self.current_order_number = self.get_next_order_number()

# #         self.grid_columnconfigure(0, weight=3, minsize=500)
# #         self.grid_columnconfigure(1, weight=2, minsize=360)
# #         self.grid_rowconfigure(0, weight=1)

# #         # Left Container
# #         self.left_container = ctk.CTkFrame(self, fg_color="transparent")
# #         self.left_container.grid(row=0, column=0, padx=5, pady=0, sticky="nsew")
# #         self.left_container.grid_columnconfigure(0, weight=1)
# #         self.left_container.grid_rowconfigure(0, weight=0)
# #         self.left_container.grid_rowconfigure(1, weight=0)
# #         self.left_container.grid_rowconfigure(2, weight=1)

# #         self.setup_customer_details()
# #         self.setup_categories()
# #         self.setup_item_grid()

# #         # Right Container (Glass Checkout Card)
# #         self.right_container = ctk.CTkFrame(
# #             self, 
# #             corner_radius=20, 
# #             fg_color="#14161d", 
# #             border_width=1, 
# #             border_color="#272a37"
# #         )
# #         self.right_container.grid(row=0, column=1, padx=(10, 0), pady=0, sticky="nsew")
# #         self.right_container.grid_columnconfigure(0, weight=1)
# #         self.right_container.grid_rowconfigure(0, weight=0)
# #         self.right_container.grid_rowconfigure(1, weight=1)
# #         self.right_container.grid_rowconfigure(2, weight=0)
# #         self.right_container.grid_rowconfigure(3, weight=0)

# #         self.setup_cart()

# #     def get_next_order_number(self):
# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()
# #         cursor.execute("SELECT seq FROM sqlite_sequence WHERE name='orders'")
# #         row = cursor.fetchone()
# #         conn.close()
# #         return row[0] + 1 if row else 1

# #     def setup_customer_details(self):
# #         cust_frame = ctk.CTkFrame(
# #             self.left_container, 
# #             corner_radius=18, 
# #             fg_color="#14161d", 
# #             border_width=1, 
# #             border_color="#272a37"
# #         )
# #         cust_frame.grid(row=0, column=0, padx=5, pady=(0, 10), sticky="ew")
# #         cust_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
# #         self.order_num_label = ctk.CTkLabel(
# #             cust_frame, 
# #             text=f"Order #{self.current_order_number:03d}", 
# #             font=ctk.CTkFont(size=18, weight="bold"), 
# #             text_color="#60a5fa"
# #         )
# #         self.order_num_label.grid(row=0, column=0, columnspan=3, padx=15, pady=(12, 6), sticky="w")

# #         # Form Inputs
# #         ctk.CTkLabel(cust_frame, text="Customer Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").grid(row=1, column=0, padx=15, sticky="w")
# #         self.cust_name = ctk.CTkEntry(cust_frame, placeholder_text="Full Name", height=36, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# #         self.cust_name.grid(row=2, column=0, padx=15, pady=(2, 12), sticky="ew")

# #         ctk.CTkLabel(cust_frame, text="Phone Number", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").grid(row=1, column=1, padx=15, sticky="w")
# #         self.cust_phone = ctk.CTkEntry(cust_frame, placeholder_text="10 Digit Phone", height=36, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# #         self.cust_phone.grid(row=2, column=1, padx=15, pady=(2, 12), sticky="ew")

# #         ctk.CTkLabel(cust_frame, text="Address / Table No", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").grid(row=1, column=2, padx=15, sticky="w")
# #         self.cust_address = ctk.CTkEntry(cust_frame, placeholder_text="Delivery Details", height=36, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
# #         self.cust_address.grid(row=2, column=2, padx=15, pady=(2, 12), sticky="ew")

# #     def setup_categories(self):
# #         self.cat_frame = ctk.CTkFrame(self.left_container, fg_color="transparent")
# #         self.cat_frame.grid(row=1, column=0, padx=0, pady=(0, 10), sticky="ew")
        
# #         self.selected_category = "All"
# #         self.cat_buttons = {}
        
# #         categories = ["All", "Indian Bread", "Main Course", "Paratha", "Starter", "Dessert", "Beverage"]
# #         for idx, cat in enumerate(categories):
# #             btn = ctk.CTkButton(
# #                 self.cat_frame, 
# #                 text=cat, 
# #                 height=34, 
# #                 corner_radius=12,
# #                 fg_color="#2563eb" if cat == "All" else "#14161d",
# #                 text_color="#ffffff" if cat == "All" else "#8e95b3",
# #                 hover_color="#1d2232",
# #                 border_width=1,
# #                 border_color="#2563eb" if cat == "All" else "#272a37",
# #                 command=lambda c=cat: self.select_category(c)
# #             )
# #             btn.grid(row=0, column=idx, padx=(0, 8), pady=2)
# #             self.cat_buttons[cat] = btn

# #     def select_category(self, category):
# #         self.selected_category = category
# #         for cat, btn in self.cat_buttons.items():
# #             if cat == category:
# #                 btn.configure(fg_color="#2563eb", text_color="#ffffff", border_color="#2563eb")
# #             else:
# #                 btn.configure(fg_color="#14161d", text_color="#8e95b3", border_color="#272a37")
# #         self.load_items()

# #     def setup_item_grid(self):
# #         self.grid_scroll = ctk.CTkScrollableFrame(self.left_container, fg_color="transparent")
# #         self.grid_scroll.grid(row=2, column=0, padx=0, pady=0, sticky="nsew")
# #         self.load_items()

# #     def load_items(self):
# #         for widget in self.grid_scroll.winfo_children():
# #             widget.destroy()

# #         conn = sqlite3.connect(self.db_path)
# #         conn.row_factory = sqlite3.Row
# #         cursor = conn.cursor()

# #         if self.selected_category == "All":
# #             cursor.execute("SELECT * FROM items ORDER BY category, name")
# #         else:
# #             cursor.execute("SELECT * FROM items WHERE category = ? ORDER BY name", (self.selected_category,))
        
# #         items = cursor.fetchall()
# #         conn.close()

# #         num_columns = 3
# #         self.grid_scroll.grid_columnconfigure(list(range(num_columns)), weight=1, minsize=150)

# #         for idx, row in enumerate(items):
# #             item = dict(row)
# #             r = idx // num_columns
# #             c = idx % num_columns

# #             # Glass Card Item Container
# #             card = ctk.CTkFrame(
# #                 self.grid_scroll, 
# #                 corner_radius=16, 
# #                 height=220, 
# #                 fg_color="#14161d", 
# #                 border_width=1, 
# #                 border_color="#272a37"
# #             )
# #             card.grid(row=r, column=c, padx=6, pady=6, sticky="nsew")
# #             card.grid_propagate(False)

# #             img_label = ctk.CTkLabel(card, text="", height=95, fg_color="#1a1d27", corner_radius=10)
# #             img_label.pack(fill="x", padx=8, pady=(8, 4))
            
# #             if item['image_path']:
# #                 abs_path = os.path.join(os.path.dirname(self.db_path), item['image_path'])
# #                 if os.path.exists(abs_path):
# #                     try:
# #                         img = Image.open(abs_path)
# #                         img.thumbnail((160, 95))
# #                         ctk_img = ctk.CTkImage(light_image=img, size=(160, 95))
# #                         img_label.configure(image=ctk_img)
# #                         img_label._image = ctk_img
# #                     except Exception as e:
# #                         print("Error loading grid image:", e)

# #             title_lbl = ctk.CTkLabel(card, text=item['name'], font=ctk.CTkFont(size=13, weight="bold"), text_color="#f1f5f9")
# #             title_lbl.pack(anchor="w", padx=10)

# #             btn_frame = ctk.CTkFrame(card, fg_color="transparent")
# #             btn_frame.pack(fill="x", padx=8, pady=(4, 8))

# #             if item['has_half_price']:
# #                 btn_frame.grid_columnconfigure(0, weight=1)
# #                 btn_frame.grid_columnconfigure(1, weight=1)

# #                 f_btn = ctk.CTkButton(
# #                     btn_frame, text=f"Full ₹{item['price_full']:.0f}", height=28, 
# #                     font=ctk.CTkFont(size=11, weight="bold"), fg_color="#16a34a", hover_color="#15803d", corner_radius=8,
# #                     command=lambda i=item: self.add_to_cart(i, 'Full')
# #                 )
# #                 f_btn.grid(row=0, column=0, padx=(0, 2), sticky="ew")

# #                 h_btn = ctk.CTkButton(
# #                     btn_frame, text=f"Half ₹{item['price_half']:.0f}", height=28, 
# #                     font=ctk.CTkFont(size=11, weight="bold"), fg_color="#d97706", hover_color="#b45309", corner_radius=8,
# #                     command=lambda i=item: self.add_to_cart(i, 'Half')
# #                 )
# #                 h_btn.grid(row=0, column=1, padx=(2, 0), sticky="ew")
# #             else:
# #                 price_lbl = ctk.CTkLabel(btn_frame, text=f"₹{item['price_full']:.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#4ade80")
# #                 price_lbl.pack(side="left", padx=2)

# #                 add_btn = ctk.CTkButton(
# #                     btn_frame, text="+ Add", height=28, width=70, 
# #                     fg_color="#2563eb", hover_color="#1d4ed8", corner_radius=8, font=ctk.CTkFont(size=12, weight="bold"),
# #                     command=lambda i=item: self.add_to_cart(i, 'Single')
# #                 )
# #                 add_btn.pack(side="right")

# #     def setup_cart(self):
# #         ctk.CTkLabel(
# #             self.right_container, text="Current Order Cart", 
# #             font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff"
# #         ).grid(row=0, column=0, padx=18, pady=(18, 10), sticky="w")

# #         self.cart_scroll = ctk.CTkScrollableFrame(self.right_container, fg_color="transparent")
# #         self.cart_scroll.grid(row=1, column=0, padx=10, pady=0, sticky="nsew")

# #         calc_frame = ctk.CTkFrame(self.right_container, fg_color="#1a1d27", corner_radius=14)
# #         calc_frame.grid(row=2, column=0, padx=15, pady=10, sticky="ew")
# #         calc_frame.grid_columnconfigure(0, weight=1)
# #         calc_frame.grid_columnconfigure(1, weight=1)

# #         ctk.CTkLabel(calc_frame, text="Subtotal:", font=ctk.CTkFont(size=13), text_color="#a0a5c0").grid(row=0, column=0, padx=12, pady=(10, 2), sticky="w")
# #         self.subtotal_lbl = ctk.CTkLabel(calc_frame, text="₹0.00", font=ctk.CTkFont(size=13, weight="bold"), text_color="#ffffff")
# #         self.subtotal_lbl.grid(row=0, column=1, padx=12, pady=(10, 2), sticky="e")

# #         ctk.CTkLabel(calc_frame, text="Discount:", font=ctk.CTkFont(size=13), text_color="#a0a5c0").grid(row=1, column=0, padx=12, pady=2, sticky="w")
        
# #         disc_input_frame = ctk.CTkFrame(calc_frame, fg_color="transparent")
# #         disc_input_frame.grid(row=1, column=1, padx=12, pady=2, sticky="e")
        
# #         self.discount_entry = ctk.CTkEntry(disc_input_frame, placeholder_text="0", width=55, height=26, corner_radius=6, fg_color="#12141c")
# #         self.discount_entry.pack(side="left", padx=(0, 4))
# #         self.discount_entry.bind("<KeyRelease>", lambda e: self.update_totals())

# #         self.discount_type = ctk.CTkComboBox(disc_input_frame, values=["%", "₹"], width=50, height=26, corner_radius=6, command=lambda v: self.update_totals(), fg_color="#12141c")
# #         self.discount_type.pack(side="right")
# #         self.discount_type.set("%")

# #         ctk.CTkLabel(calc_frame, text="Net Total:", font=ctk.CTkFont(size=16, weight="bold"), text_color="#ffffff").grid(row=2, column=0, padx=12, pady=(8, 12), sticky="w")
# #         self.net_total_lbl = ctk.CTkLabel(calc_frame, text="₹0.00", font=ctk.CTkFont(size=20, weight="bold"), text_color="#60a5fa")
# #         self.net_total_lbl.grid(row=2, column=1, padx=12, pady=(8, 12), sticky="e")

# #         actions_frame = ctk.CTkFrame(self.right_container, fg_color="transparent")
# #         actions_frame.grid(row=3, column=0, padx=15, pady=(5, 18), sticky="ew")
# #         actions_frame.grid_columnconfigure(0, weight=1)

# #         self.checkout_btn = ctk.CTkButton(
# #             actions_frame, text="Complete Order & Print", height=45, corner_radius=12, 
# #             fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(size=15, weight="bold"), 
# #             command=self.checkout
# #         )
# #         self.checkout_btn.grid(row=0, column=0, sticky="ew")

# #         self.clear_btn = ctk.CTkButton(
# #             actions_frame, text="Clear Cart", height=32, corner_radius=10, 
# #             fg_color="transparent", text_color="#ef4444", hover_color="#20151a", 
# #             command=self.clear_order
# #         )
# #         self.clear_btn.grid(row=1, column=0, pady=(6, 0), sticky="ew")

# #     def add_to_cart(self, item, plate_type):
# #         price = item['price_full'] if plate_type in ('Full', 'Single') else item['price_half']
# #         for cart_item in self.cart:
# #             if cart_item['item_id'] == item['id'] and cart_item['plate_type'] == plate_type:
# #                 cart_item['quantity'] += 1
# #                 cart_item['total'] = cart_item['quantity'] * cart_item['price']
# #                 self.load_cart_widgets()
# #                 self.update_totals()
# #                 return

# #         self.cart.append({
# #             'item_id': item['id'],
# #             'name': item['name'],
# #             'plate_type': plate_type,
# #             'price': price,
# #             'quantity': 1,
# #             'total': price
# #         })
# #         self.load_cart_widgets()
# #         self.update_totals()

# #     def update_quantity(self, idx, amount):
# #         self.cart[idx]['quantity'] += amount
# #         if self.cart[idx]['quantity'] <= 0:
# #             self.cart.pop(idx)
# #         else:
# #             self.cart[idx]['total'] = self.cart[idx]['quantity'] * self.cart[idx]['price']
# #         self.load_cart_widgets()
# #         self.update_totals()

# #     def load_cart_widgets(self):
# #         for widget in self.cart_scroll.winfo_children():
# #             widget.destroy()

# #         for idx, cart_item in enumerate(self.cart):
# #             item_frame = ctk.CTkFrame(
# #                 self.cart_scroll, 
# #                 fg_color="#1c1f2b", 
# #                 corner_radius=10, 
# #                 border_width=1, 
# #                 border_color="#272a37"
# #             )
# #             item_frame.pack(fill="x", pady=3, padx=2)

# #             type_suffix = f" ({cart_item['plate_type']})" if cart_item['plate_type'] != 'Single' else ""
# #             name_lbl = ctk.CTkLabel(item_frame, text=f"{cart_item['name']}{type_suffix}", font=ctk.CTkFont(size=12, weight="bold"), anchor="w", text_color="#f1f5f9")
# #             name_lbl.pack(side="left", padx=10, pady=8)

# #             ops_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
# #             ops_frame.pack(side="right", padx=8)

# #             price_lbl = ctk.CTkLabel(ops_frame, text=f"₹{cart_item['total']:.2f}", font=ctk.CTkFont(size=12, weight="bold"), text_color="#60a5fa")
# #             price_lbl.pack(side="right", padx=(8, 2))

# #             btn_sub = ctk.CTkButton(ops_frame, text="-", width=22, height=22, corner_radius=6, fg_color="#33181c", text_color="#ef4444", hover_color="#451a20", command=lambda idx=idx: self.update_quantity(idx, -1))
# #             btn_sub.pack(side="left", padx=2)

# #             qty_lbl = ctk.CTkLabel(ops_frame, text=str(cart_item['quantity']), font=ctk.CTkFont(size=12, weight="bold"))
# #             qty_lbl.pack(side="left", padx=6)

# #             btn_add = ctk.CTkButton(ops_frame, text="+", width=22, height=22, corner_radius=6, fg_color="#143224", text_color="#4ade80", hover_color="#1a4230", command=lambda idx=idx: self.update_quantity(idx, 1))
# #             btn_add.pack(side="left", padx=2)

# #     def calculate_subtotal(self):
# #         return sum(item['total'] for item in self.cart)

# #     def update_totals(self, *args):
# #         subtotal = self.calculate_subtotal()
# #         self.subtotal_lbl.configure(text=f"₹{subtotal:.2f}")

# #         discount_val = 0.0
# #         discount_str = self.discount_entry.get().strip()
# #         if discount_str:
# #             try:
# #                 discount_val = float(discount_str)
# #             except ValueError:
# #                 pass

# #         disc_type = self.discount_type.get()
# #         if disc_type == "%":
# #             total_discount = (discount_val / 100.0) * subtotal
# #         else:
# #             total_discount = discount_val

# #         total_discount = min(max(total_discount, 0), subtotal)
# #         net_total = subtotal - total_discount
# #         self.net_total_lbl.configure(text=f"₹{net_total:.2f}")

# #     def clear_order(self):
# #         self.cart = []
# #         self.load_cart_widgets()
# #         self.cust_name.delete(0, 'end')
# #         self.cust_phone.delete(0, 'end')
# #         self.cust_address.delete(0, 'end')
# #         self.discount_entry.delete(0, 'end')
# #         self.update_totals()

# #     def checkout(self):
# #         name = self.cust_name.get().strip()
# #         phone = self.cust_phone.get().strip()
# #         address = self.cust_address.get().strip()

# #         if not name or not phone or not address:
# #             messagebox.showerror("Error", "Please fill in all customer details.")
# #             return

# #         if not self.cart:
# #             messagebox.showerror("Error", "Cart is empty.")
# #             return

# #         subtotal = self.calculate_subtotal()
# #         discount_val = 0.0
# #         discount_str = self.discount_entry.get().strip()
# #         if discount_str:
# #             try:
# #                 discount_val = float(discount_str)
# #             except ValueError:
# #                 pass

# #         disc_type = self.discount_type.get()
# #         total_discount = (discount_val / 100.0) * subtotal if disc_type == "%" else discount_val
# #         total_discount = min(total_discount, subtotal)
# #         total = subtotal - total_discount
# #         date_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()

# #         try:
# #             cursor.execute("""
# #             INSERT INTO orders (customer_name, customer_phone, customer_address, subtotal, discount, total, date_time)
# #             VALUES (?, ?, ?, ?, ?, ?, ?)
# #             """, (name, phone, address, subtotal, total_discount, total, date_time_str))
# #             order_id = cursor.lastrowid

# #             for item in self.cart:
# #                 cursor.execute("""
# #                 INSERT INTO order_items (order_id, item_id, plate_type, quantity, price, total)
# #                 VALUES (?, ?, ?, ?, ?, ?)
# #                 """, (order_id, item['item_id'], item['plate_type'], item['quantity'], item['price'], item['total']))

# #             conn.commit()
# #             self.show_receipt_window(order_id, name, phone, address, date_time_str, subtotal, total_discount, total)
# #             self.clear_order()
# #             self.current_order_number = self.get_next_order_number()
# #             self.order_num_label.configure(text=f"Order #{self.current_order_number:03d}")

# #         except Exception as e:
# #             conn.rollback()
# #             messagebox.showerror("Database Error", f"Failed to save order: {e}")
# #         finally:
# #             conn.close()

# #     def show_receipt_window(self, order_id, name, phone, address, date_time, subtotal, discount, total):
# #         receipt_win = ctk.CTkToplevel(self)
# #         receipt_win.title(f"Bill Receipt - Order #{order_id}")
# #         receipt_win.geometry("400x580")
# #         receipt_win.configure(fg_color="#0d0e12")
# #         receipt_win.grab_set()

# #         receipt_win.grid_columnconfigure(0, weight=1)
# #         receipt_win.grid_rowconfigure(0, weight=1)
# #         receipt_win.grid_rowconfigure(1, weight=0)

# #         receipt_text = f"""
# # ========================================
# #             CLOUD KITCHEN
# # ========================================
# # Order Number: #{order_id}
# # Date/Time: {date_time}
# # ----------------------------------------
# # CUSTOMER DETAILS:
# # Name: {name}
# # Phone: {phone}
# # Address: {address}
# # ----------------------------------------
# # ITEMS ORDERED:
# # """
# #         for item in self.cart:
# #             plate_info = f"({item['plate_type']})" if item['plate_type'] != 'Single' else ""
# #             item_row = f"{item['name']} {plate_info}"
# #             qty_price = f"{item['quantity']} x ₹{item['price']:.2f}"
# #             receipt_text += f"{item_row:<26} {qty_price:>12}\n"

# #         receipt_text += f"""----------------------------------------
# # Subtotal:                        ₹{subtotal:>7.2f}
# # Discount:                        ₹{discount:>7.2f}
# # ========================================
# # GRAND TOTAL:                     ₹{total:>7.2f}
# # ========================================
# #        Thank you for your order!
# # ========================================
# # """

# #         textbox = ctk.CTkTextbox(receipt_win, font=("Courier", 12), fg_color="#14161d", text_color="#f1f5f9", corner_radius=12)
# #         textbox.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
# #         textbox.insert("1.0", receipt_text)
# #         textbox.configure(state="disabled")

# #         btn_frame = ctk.CTkFrame(receipt_win, fg_color="transparent")
# #         btn_frame.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="ew")
# #         btn_frame.grid_columnconfigure((0, 1), weight=1)

# #         def print_simulate():
# #             file_name = f"Order_{order_id}_Receipt.txt"
# #             with open(file_name, "w", encoding="utf-8") as f:
# #                 f.write(receipt_text)
# #             messagebox.showinfo("Receipt Printed", f"Saved receipt to {file_name}")
# #             receipt_win.destroy()

# #         print_btn = ctk.CTkButton(btn_frame, text="Print Receipt", fg_color="#16a34a", hover_color="#15803d", corner_radius=10, command=print_simulate)
# #         print_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")

# #         close_btn = ctk.CTkButton(btn_frame, text="Close", fg_color="#272a37", hover_color="#333a50", corner_radius=10, command=receipt_win.destroy)
# #         close_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")

# import customtkinter as ctk
# from tkinter import messagebox
# import sqlite3
# import os
# from PIL import Image
# from datetime import datetime
# import database

# class POSFrame(ctk.CTkFrame):
#     def __init__(self, parent, db_path=database.DB_PATH):
#         super().__init__(parent, fg_color="transparent")
#         self.db_path = db_path
#         self.cart = []
#         self.selected_payment_method = "Cash"  # Default Payment Option

#         self.grid_columnconfigure(0, weight=3)
#         self.grid_columnconfigure(1, weight=1, minsize=380)
#         self.grid_rowconfigure(0, weight=1)

#         # Left Container (Food Menu Grid)
#         self.left_container = ctk.CTkFrame(self, fg_color="transparent")
#         self.left_container.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="nsew")
#         self.left_container.grid_columnconfigure(0, weight=1)
#         self.left_container.grid_rowconfigure(1, weight=1)

#         self.setup_categories()
#         self.setup_item_grid()

#         # Right Container (Order Cart & Checkout)
#         self.right_container = ctk.CTkFrame(self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
#         self.right_container.grid(row=0, column=1, sticky="nsew")
#         self.right_container.grid_columnconfigure(0, weight=1)
#         self.right_container.grid_rowconfigure(1, weight=1)

#         self.setup_cart()

#     def setup_categories(self):
#         self.cat_frame = ctk.CTkFrame(self.left_container, fg_color="transparent")
#         self.cat_frame.grid(row=0, column=0, pady=(0, 10), sticky="ew")
        
#         self.selected_category = "All"
#         self.cat_buttons = {}
        
#         categories = ["All", "Indian Bread", "Main Course", "Paratha", "Starter", "Dessert", "Beverage"]
#         for idx, cat in enumerate(categories):
#             btn = ctk.CTkButton(
#                 self.cat_frame, text=cat, height=36, corner_radius=10,
#                 fg_color="#dc2626" if cat == "All" else "#ffffff",
#                 text_color="#ffffff" if cat == "All" else "#64748b",
#                 hover_color="#ef4444", border_width=1, border_color="#e2e8f0",
#                 font=ctk.CTkFont(size=12, weight="bold"),
#                 command=lambda c=cat: self.select_category(c)
#             )
#             btn.grid(row=0, column=idx, padx=(0, 6), pady=2)
#             self.cat_buttons[cat] = btn

#     def select_category(self, category):
#         self.selected_category = category
#         for cat, btn in self.cat_buttons.items():
#             if cat == category:
#                 btn.configure(fg_color="#dc2626", text_color="#ffffff")
#             else:
#                 btn.configure(fg_color="#ffffff", text_color="#64748b")
#         self.load_items()

#     def setup_item_grid(self):
#         self.grid_scroll = ctk.CTkScrollableFrame(self.left_container, fg_color="transparent")
#         self.grid_scroll.grid(row=1, column=0, sticky="nsew")
#         self.load_items()

#     def load_items(self):
#         for widget in self.grid_scroll.winfo_children():
#             widget.destroy()

#         conn = sqlite3.connect(self.db_path)
#         conn.row_factory = sqlite3.Row
#         cursor = conn.cursor()

#         if self.selected_category == "All":
#             cursor.execute("SELECT * FROM items ORDER BY category, name")
#         else:
#             cursor.execute("SELECT * FROM items WHERE category = ? ORDER BY name", (self.selected_category,))
        
#         items = cursor.fetchall()
#         conn.close()

#         num_columns = 3
#         self.grid_scroll.grid_columnconfigure(list(range(num_columns)), weight=1, minsize=160)

#         for idx, row in enumerate(items):
#             item = dict(row)
#             r, c = idx // num_columns, idx % num_columns

#             card = ctk.CTkFrame(self.grid_scroll, corner_radius=14, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
#             card.grid(row=r, column=c, padx=6, pady=6, sticky="nsew")

#             img_label = ctk.CTkLabel(card, text="", height=100, fg_color="#f8fafc", corner_radius=10)
#             img_label.pack(fill="x", padx=8, pady=(8, 4))
            
#             if item['image_path']:
#                 abs_path = os.path.join(os.path.dirname(self.db_path), item['image_path'])
#                 if os.path.exists(abs_path):
#                     try:
#                         img = Image.open(abs_path)
#                         img.thumbnail((160, 100))
#                         ctk_img = ctk.CTkImage(light_image=img, size=(160, 100))
#                         img_label.configure(image=ctk_img)
#                         img_label._image = ctk_img
#                     except Exception:
#                         pass

#             title_lbl = ctk.CTkLabel(card, text=item['name'], font=ctk.CTkFont(size=13, weight="bold"), text_color="#1e293b")
#             title_lbl.pack(anchor="w", padx=10)

#             btn_frame = ctk.CTkFrame(card, fg_color="transparent")
#             btn_frame.pack(fill="x", padx=8, pady=(4, 8))

#             if item['has_half_price']:
#                 btn_frame.grid_columnconfigure((0, 1), weight=1)
#                 ctk.CTkButton(
#                     btn_frame, text=f"Full ₹{item['price_full']:.0f}", height=28, corner_radius=8,
#                     fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(size=11, weight="bold"),
#                     command=lambda i=item: self.add_to_cart(i, 'Full')
#                 ).grid(row=0, column=0, padx=(0, 2), sticky="ew")

#                 ctk.CTkButton(
#                     btn_frame, text=f"Half ₹{item['price_half']:.0f}", height=28, corner_radius=8,
#                     fg_color="#d97706", hover_color="#b45309", font=ctk.CTkFont(size=11, weight="bold"),
#                     command=lambda i=item: self.add_to_cart(i, 'Half')
#                 ).grid(row=0, column=1, padx=(2, 0), sticky="ew")
#             else:
#                 price_lbl = ctk.CTkLabel(btn_frame, text=f"₹{item['price_full']:.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#16a34a")
#                 price_lbl.pack(side="left", padx=2)

#                 ctk.CTkButton(
#                     btn_frame, text="+ Add", height=28, width=70, corner_radius=8,
#                     fg_color="#dc2626", hover_color="#b91c1c", font=ctk.CTkFont(size=12, weight="bold"),
#                     command=lambda i=item: self.add_to_cart(i, 'Single')
#                 ).pack(side="right")

#     def setup_cart(self):
#         # Header
#         ctk.CTkLabel(self.right_container, text="Current Order Cart", font=ctk.CTkFont(size=16, weight="bold"), text_color="#0f172a").grid(row=0, column=0, padx=16, pady=(16, 8), sticky="w")

#         # Cart Scroll View
#         self.cart_scroll = ctk.CTkScrollableFrame(self.right_container, fg_color="transparent")
#         self.cart_scroll.grid(row=1, column=0, padx=10, sticky="nsew")

#         # Checkout & Payments Frame
#         checkout_panel = ctk.CTkFrame(self.right_container, fg_color="#f8fafc", corner_radius=12)
#         checkout_panel.grid(row=2, column=0, padx=12, pady=12, sticky="ew")
#         checkout_panel.grid_columnconfigure((0, 1), weight=1)

#         ctk.CTkLabel(checkout_panel, text="Subtotal:", font=ctk.CTkFont(size=12), text_color="#64748b").grid(row=0, column=0, padx=12, pady=(10, 2), sticky="w")
#         self.subtotal_lbl = ctk.CTkLabel(checkout_panel, text="₹0.00", font=ctk.CTkFont(size=12, weight="bold"), text_color="#0f172a")
#         self.subtotal_lbl.grid(row=0, column=1, padx=12, pady=(10, 2), sticky="e")

#         ctk.CTkLabel(checkout_panel, text="Total Amount:", font=ctk.CTkFont(size=14, weight="bold"), text_color="#0f172a").grid(row=1, column=0, padx=12, pady=(8, 10), sticky="w")
#         self.net_total_lbl = ctk.CTkLabel(checkout_panel, text="₹0.00", font=ctk.CTkFont(size=18, weight="bold"), text_color="#dc2626")
#         self.net_total_lbl.grid(row=1, column=1, padx=12, pady=(8, 10), sticky="e")

#         # Payment Methods (ONLY CASH & UPI)
#         ctk.CTkLabel(checkout_panel, text="Payment Method", font=ctk.CTkFont(size=12, weight="bold"), text_color="#64748b").grid(row=2, column=0, columnspan=2, padx=12, pady=(5, 4), sticky="w")
        
#         pay_frame = ctk.CTkFrame(checkout_panel, fg_color="transparent")
#         pay_frame.grid(row=3, column=0, columnspan=2, padx=12, pady=(0, 12), sticky="ew")
#         pay_frame.grid_columnconfigure((0, 1), weight=1)

#         self.btn_pay_cash = ctk.CTkButton(
#             pay_frame, text="💵 Cash", height=36, corner_radius=8,
#             fg_color="#dc2626", text_color="#ffffff", font=ctk.CTkFont(weight="bold"),
#             command=lambda: self.set_payment_method("Cash")
#         )
#         self.btn_pay_cash.grid(row=0, column=0, padx=(0, 4), sticky="ew")

#         self.btn_pay_upi = ctk.CTkButton(
#             pay_frame, text="📱 UPI", height=36, corner_radius=8,
#             fg_color="#ffffff", text_color="#64748b", border_width=1, border_color="#cbd5e1", font=ctk.CTkFont(weight="bold"),
#             command=lambda: self.set_payment_method("UPI")
#         )
#         self.btn_pay_upi.grid(row=0, column=1, padx=(4, 0), sticky="ew")

#         # Checkout Button
#         self.checkout_btn = ctk.CTkButton(
#             self.right_container, text="Print Bill & Complete", height=42, corner_radius=10,
#             fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(size=14, weight="bold"),
#             command=self.checkout
#         )
#         self.checkout_btn.grid(row=3, column=0, padx=12, pady=(0, 12), sticky="ew")

#     def set_payment_method(self, method):
#         self.selected_payment_method = method
#         if method == "Cash":
#             self.btn_pay_cash.configure(fg_color="#dc2626", text_color="#ffffff", border_width=0)
#             self.btn_pay_upi.configure(fg_color="#ffffff", text_color="#64748b", border_width=1)
#         else:
#             self.btn_pay_upi.configure(fg_color="#dc2626", text_color="#ffffff", border_width=0)
#             self.btn_pay_cash.configure(fg_color="#ffffff", text_color="#64748b", border_width=1)

#     def add_to_cart(self, item, plate_type):
#         price = item['price_full'] if plate_type in ('Full', 'Single') else item['price_half']
#         for cart_item in self.cart:
#             if cart_item['item_id'] == item['id'] and cart_item['plate_type'] == plate_type:
#                 cart_item['quantity'] += 1
#                 cart_item['total'] = cart_item['quantity'] * cart_item['price']
#                 self.load_cart_widgets()
#                 self.update_totals()
#                 return

#         self.cart.append({'item_id': item['id'], 'name': item['name'], 'plate_type': plate_type, 'price': price, 'quantity': 1, 'total': price})
#         self.load_cart_widgets()
#         self.update_totals()

#     def update_quantity(self, idx, amount):
#         self.cart[idx]['quantity'] += amount
#         if self.cart[idx]['quantity'] <= 0:
#             self.cart.pop(idx)
#         else:
#             self.cart[idx]['total'] = self.cart[idx]['quantity'] * self.cart[idx]['price']
#         self.load_cart_widgets()
#         self.update_totals()

#     def load_cart_widgets(self):
#         for widget in self.cart_scroll.winfo_children():
#             widget.destroy()

#         for idx, cart_item in enumerate(self.cart):
#             item_frame = ctk.CTkFrame(self.cart_scroll, fg_color="#f8fafc", corner_radius=8, border_width=1, border_color="#e2e8f0")
#             item_frame.pack(fill="x", pady=3)

#             type_suffix = f" ({cart_item['plate_type']})" if cart_item['plate_type'] != 'Single' else ""
#             name_lbl = ctk.CTkLabel(item_frame, text=f"{cart_item['name']}{type_suffix}", font=ctk.CTkFont(size=12, weight="bold"), text_color="#0f172a")
#             name_lbl.pack(side="left", padx=8, pady=6)

#             ops_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
#             ops_frame.pack(side="right", padx=6)

#             ctk.CTkLabel(ops_frame, text=f"₹{cart_item['total']:.2f}", font=ctk.CTkFont(size=12, weight="bold"), text_color="#dc2626").pack(side="right", padx=6)

#             ctk.CTkButton(ops_frame, text="-", width=20, height=20, corner_radius=4, fg_color="#fee2e2", text_color="#dc2626", command=lambda i=idx: self.update_quantity(i, -1)).pack(side="left", padx=1)
#             ctk.CTkLabel(ops_frame, text=str(cart_item['quantity']), font=ctk.CTkFont(size=11, weight="bold")).pack(side="left", padx=4)
#             ctk.CTkButton(ops_frame, text="+", width=20, height=20, corner_radius=4, fg_color="#dcfce7", text_color="#16a34a", command=lambda i=idx: self.update_quantity(i, 1)).pack(side="left", padx=1)

#     def calculate_subtotal(self):
#         return sum(item['total'] for item in self.cart)

#     def update_totals(self):
#         subtotal = self.calculate_subtotal()
#         self.subtotal_lbl.configure(text=f"₹{subtotal:.2f}")
#         self.net_total_lbl.configure(text=f"₹{subtotal:.2f}")

#     def checkout(self):
#         if not self.cart:
#             messagebox.showerror("Error", "Cart is empty.")
#             return

#         subtotal = self.calculate_subtotal()
#         date_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()

#         try:
#             cursor.execute("""
#             INSERT INTO orders (customer_name, customer_phone, customer_address, subtotal, discount, total, date_time)
#             VALUES (?, ?, ?, ?, ?, ?, ?)
#             """, ("Walk-in Customer", "", "Dine-In", subtotal, 0, subtotal, date_time_str))
#             order_id = cursor.lastrowid

#             for item in self.cart:
#                 cursor.execute("""
#                 INSERT INTO order_items (order_id, item_id, plate_type, quantity, price, total)
#                 VALUES (?, ?, ?, ?, ?, ?)
#                 """, (order_id, item['item_id'], item['plate_type'], item['quantity'], item['price'], item['total']))

#             conn.commit()
#             messagebox.showinfo("Order Placed", f"Order #{order_id} processed successfully via {self.selected_payment_method}!")
#             self.cart = []
#             self.load_cart_widgets()
#             self.update_totals()

#         except Exception as e:
#             conn.rollback()
#             messagebox.showerror("Database Error", f"Failed: {e}")
#         finally:
#             conn.close()

import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import os
from PIL import Image, ImageEnhance
from datetime import datetime
import database

class POSFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path
        self.logo_path = logo_path
        self.cart = []
        self.current_order_number = self.get_next_order_number()

        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1, minsize=380)
        self.grid_rowconfigure(0, weight=1)

        self.setup_background()

        # Left Column: Customer Form + Category Bar + Item Grid
        self.left_container = ctk.CTkFrame(self, fg_color="transparent")
        self.left_container.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="nsew")
        self.left_container.grid_columnconfigure(0, weight=1)
        self.left_container.grid_rowconfigure(0, weight=0)  # Customer Details
        self.left_container.grid_rowconfigure(1, weight=0)  # Category Bar
        self.left_container.grid_rowconfigure(2, weight=1)  # Item Grid

        self.setup_customer_details()
        self.setup_categories()
        self.setup_item_grid()

        # Right Column: Cart Panel
        self.right_container = ctk.CTkFrame(self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
        self.right_container.grid(row=0, column=1, sticky="nsew")
        self.right_container.grid_columnconfigure(0, weight=1)
        self.right_container.grid_rowconfigure(1, weight=1)

        self.setup_cart()

    def setup_background(self):
        if self.logo_path and os.path.exists(self.logo_path):
            try:
                bg_img = Image.open(self.logo_path).convert("RGBA")
                alpha = bg_img.split()[3]
                alpha = ImageEnhance.Brightness(alpha).enhance(0.30)
                bg_img.putalpha(alpha)

                ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(420, 420))
                self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
                self.bg_label.place(relx=0.35, rely=0.5, anchor="center")
            except Exception as e:
                print("Error setting POS background:", e)

    def get_next_order_number(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT MAX(order_number) FROM orders")
        row = cursor.fetchone()
        conn.close()
        return (row[0] + 1) if row and row[0] is not None else 1

    def setup_customer_details(self):
        cust_frame = ctk.CTkFrame(self.left_container, corner_radius=12, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
        cust_frame.grid(row=0, column=0, pady=(0, 10), sticky="ew")
        cust_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.order_num_lbl = ctk.CTkLabel(cust_frame, text=f"Order #{self.current_order_number:03d}", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1b4332")
        self.order_num_lbl.grid(row=0, column=0, columnspan=3, padx=12, pady=(8, 2), sticky="w")

        self.cust_name = ctk.CTkEntry(cust_frame, placeholder_text="Customer Name", height=34, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
        self.cust_name.grid(row=1, column=0, padx=8, pady=(2, 10), sticky="ew")

        self.cust_phone = ctk.CTkEntry(cust_frame, placeholder_text="Phone Number", height=34, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
        self.cust_phone.grid(row=1, column=1, padx=8, pady=(2, 10), sticky="ew")

        self.cust_address = ctk.CTkEntry(cust_frame, placeholder_text="Address / Table No", height=34, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
        self.cust_address.grid(row=1, column=2, padx=8, pady=(2, 10), sticky="ew")

    def setup_categories(self):
        cat_row = ctk.CTkFrame(self.left_container, fg_color="transparent")
        cat_row.grid(row=1, column=0, pady=(0, 10), sticky="ew")
        cat_row.grid_columnconfigure(0, weight=1)

        self.cat_frame = ctk.CTkScrollableFrame(cat_row, orientation="horizontal", height=45, fg_color="transparent")
        self.cat_frame.grid(row=0, column=0, sticky="ew")

        ctk.CTkButton(
            cat_row, text="+ Custom Item", height=34, width=130, corner_radius=8,
            fg_color="#d97706", hover_color="#b45309", font=ctk.CTkFont(size=12, weight="bold"),
            command=self.open_custom_item_dialog
        ).grid(row=0, column=1, padx=(8, 0))

        self.selected_category = "All"
        self.cat_buttons = {}

        categories = ["All", "Parathas", "Indian Bread", "Rice", "Main Course", "Snacks", "Combo", "Veg Thali", "Custom"]
        for idx, cat in enumerate(categories):
            btn = ctk.CTkButton(
                self.cat_frame, text=cat, height=34, corner_radius=8,
                fg_color="#1b4332" if cat == "All" else "#ffffff",
                text_color="#ffffff" if cat == "All" else "#526156",
                hover_color="#2d6a4f", border_width=1, border_color="#e2e8f0",
                font=ctk.CTkFont(size=12, weight="bold"),
                command=lambda c=cat: self.select_category(c)
            )
            btn.pack(side="left", padx=(0, 6), pady=2)
            self.cat_buttons[cat] = btn

    def select_category(self, category):
        self.selected_category = category
        for cat, btn in self.cat_buttons.items():
            if cat == category:
                btn.configure(fg_color="#1b4332", text_color="#ffffff")
            else:
                btn.configure(fg_color="#ffffff", text_color="#526156")
        self.load_items()

    def open_custom_item_dialog(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Add Custom Item")
        dialog.geometry("380x340")
        dialog.configure(fg_color="#ffffff")
        dialog.grab_set()
        dialog.resizable(False, False)

        ctk.CTkLabel(
            dialog, text="Add Custom Item", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1b4332"
        ).pack(anchor="w", padx=20, pady=(20, 4))
        ctk.CTkLabel(
            dialog, text="For items a customer asks for that aren't on the menu yet.\nIt's saved permanently so anyone can order it again.",
            font=ctk.CTkFont(size=11), text_color="#64748b", justify="left"
        ).pack(anchor="w", padx=20, pady=(0, 14))

        ctk.CTkLabel(dialog, text="Item Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20)
        name_entry = ctk.CTkEntry(dialog, placeholder_text="e.g., Extra Spicy Dal", height=36, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
        name_entry.pack(fill="x", padx=20, pady=(2, 10))

        ctk.CTkLabel(dialog, text="Category", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20)
        categories = ["Custom", "Parathas", "Indian Bread", "Rice", "Main Course", "Snacks", "Combo", "Veg Thali"]
        category_combo = ctk.CTkComboBox(dialog, values=categories, height=36, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
        category_combo.set("Custom")
        category_combo.pack(fill="x", padx=20, pady=(2, 10))

        ctk.CTkLabel(dialog, text="Price", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20)
        price_entry = ctk.CTkEntry(dialog, placeholder_text="0.00", height=36, corner_radius=8, fg_color="#f8fafc", border_color="#cbd5e1")
        price_entry.pack(fill="x", padx=20, pady=(2, 14))

        def submit():
            name = name_entry.get().strip()
            category = category_combo.get().strip() or "Custom"
            price_str = price_entry.get().strip()

            if not name:
                messagebox.showerror("Error", "Please enter an item name.", parent=dialog)
                return
            try:
                price = float(price_str)
                if price <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid price.", parent=dialog)
                return

            try:
                item = self.save_custom_item(name, category, price)
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "An item with this name already exists.", parent=dialog)
                return

            self.add_to_cart(item, 'Single')
            dialog.destroy()

        ctk.CTkButton(
            dialog, text="Add to Order", height=40, corner_radius=10,
            fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold"),
            command=submit
        ).pack(fill="x", padx=20, pady=(0, 8))

        ctk.CTkButton(
            dialog, text="Cancel", height=32, corner_radius=8,
            fg_color="transparent", text_color="#64748b", hover_color="#f1f5f9",
            command=dialog.destroy
        ).pack(fill="x", padx=20)

    def save_custom_item(self, name, category, price):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            item_id = database.new_id()
            cursor.execute("""
                INSERT INTO items (id, name, category, image_path, price_full, price_half, has_half_price)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (item_id, name, category, None, price, None, 0))
            database.record_change(cursor, 'items', item_id, 'INSERT', database.row_as_dict(cursor, 'items', item_id))
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

        self.load_items()
        return {'id': item_id, 'name': name, 'price_full': price, 'price_half': None, 'has_half_price': 0}

    def setup_item_grid(self):
        self.item_area = ctk.CTkFrame(self.left_container, fg_color="transparent")
        self.item_area.grid(row=2, column=0, sticky="nsew")
        self.item_area.grid_columnconfigure(0, weight=1)
        self.item_area.grid_rowconfigure(0, weight=1)

        self.grid_scroll = ctk.CTkScrollableFrame(self.item_area, fg_color="transparent")
        self.grid_scroll.grid(row=0, column=0, sticky="nsew")

        self.load_items()

    def load_items(self):
        for widget in self.grid_scroll.winfo_children():
            widget.destroy()

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        if self.selected_category == "All":
            cursor.execute("SELECT * FROM items WHERE deleted_at IS NULL ORDER BY category, name")
        else:
            cursor.execute("SELECT * FROM items WHERE category = ? AND deleted_at IS NULL ORDER BY name", (self.selected_category,))

        items = [dict(row) for row in cursor.fetchall()]
        conn.close()

        # Fixed 3-column layout, every card the same size regardless of
        # content (pricing type, image presence, title length).
        num_columns = 3
        CARD_HEIGHT = 270
        IMG_HEIGHT = 90
        for col in range(num_columns):
            self.grid_scroll.grid_columnconfigure(col, weight=1, minsize=200)

        if not items:
            ctk.CTkLabel(
                self.grid_scroll, text="No matching items found.",
                font=ctk.CTkFont(size=13), text_color="#94a3b8"
            ).grid(row=0, column=0, columnspan=num_columns, pady=30)

        for idx, item in enumerate(items):
            r, c = idx // num_columns, idx % num_columns

            card = ctk.CTkFrame(self.grid_scroll, corner_radius=12, height=CARD_HEIGHT, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
            card.grid(row=r, column=c, padx=6, pady=6, sticky="nsew")
            card.pack_propagate(False)

            img_label = ctk.CTkLabel(card, text="", height=IMG_HEIGHT, fg_color="#f8fafc", corner_radius=8)
            img_label.pack(fill="x", padx=8, pady=(8, 4))

            if item['image_path']:
                abs_path = os.path.join(os.path.dirname(self.db_path), item['image_path'])
                if os.path.exists(abs_path):
                    try:
                        img = Image.open(abs_path)
                        img.thumbnail((200, IMG_HEIGHT))
                        ctk_img = ctk.CTkImage(light_image=img, size=(200, IMG_HEIGHT))
                        img_label.configure(image=ctk_img)
                        img_label._image = ctk_img
                    except Exception:
                        pass

            title_lbl = ctk.CTkLabel(
                card, text=item['name'], font=ctk.CTkFont(size=12, weight="bold"), text_color="#1e293b",
                wraplength=170, justify="left", anchor="nw"
            )
            title_lbl.pack(fill="both", expand=True, anchor="nw", padx=10, pady=(2, 4))

            btn_frame = ctk.CTkFrame(card, fg_color="transparent")
            btn_frame.pack(side="bottom", fill="x", padx=8, pady=(0, 8))

            if item['has_half_price']:
                btn_frame.grid_columnconfigure((0, 1), weight=1)
                ctk.CTkButton(
                    btn_frame, text=f"Full ₹{item['price_full']:.0f}", height=30, corner_radius=6,
                    fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(size=11, weight="bold"),
                    command=lambda i=item: self.add_to_cart(i, 'Full')
                ).grid(row=0, column=0, padx=(0, 2), sticky="ew")

                ctk.CTkButton(
                    btn_frame, text=f"Half ₹{item['price_half']:.0f}", height=30, corner_radius=6,
                    fg_color="#d97706", hover_color="#b45309", font=ctk.CTkFont(size=11, weight="bold"),
                    command=lambda i=item: self.add_to_cart(i, 'Half')
                ).grid(row=0, column=1, padx=(2, 0), sticky="ew")
            else:
                price_lbl = ctk.CTkLabel(btn_frame, text=f"₹{item['price_full']:.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#16a34a")
                price_lbl.pack(side="left", padx=2)

                ctk.CTkButton(
                    btn_frame, text="+ Add", height=30, width=80, corner_radius=6,
                    fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(size=12, weight="bold"),
                    command=lambda i=item: self.add_to_cart(i, 'Single')
                ).pack(side="right")

    def setup_cart(self):
        ctk.CTkLabel(self.right_container, text="Current Order Cart", font=ctk.CTkFont(size=16, weight="bold"), text_color="#0f172a").grid(row=0, column=0, padx=16, pady=(16, 8), sticky="w")

        self.cart_scroll = ctk.CTkScrollableFrame(self.right_container, fg_color="transparent")
        self.cart_scroll.grid(row=1, column=0, padx=10, sticky="nsew")

        checkout_panel = ctk.CTkFrame(self.right_container, fg_color="#f8fafc", corner_radius=12)
        checkout_panel.grid(row=2, column=0, padx=12, pady=12, sticky="ew")
        checkout_panel.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(checkout_panel, text="Subtotal:", font=ctk.CTkFont(size=12), text_color="#64748b").grid(row=0, column=0, padx=12, pady=(10, 2), sticky="w")
        self.subtotal_lbl = ctk.CTkLabel(checkout_panel, text="₹0.00", font=ctk.CTkFont(size=12, weight="bold"), text_color="#0f172a")
        self.subtotal_lbl.grid(row=0, column=1, padx=12, pady=(10, 2), sticky="e")

        ctk.CTkLabel(checkout_panel, text="Total Amount:", font=ctk.CTkFont(size=14, weight="bold"), text_color="#0f172a").grid(row=1, column=0, padx=12, pady=(8, 10), sticky="w")
        self.net_total_lbl = ctk.CTkLabel(checkout_panel, text="₹0.00", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1b4332")
        self.net_total_lbl.grid(row=1, column=1, padx=12, pady=(8, 10), sticky="e")

        self.checkout_btn = ctk.CTkButton(
            self.right_container, text="Print Bill & Complete", height=42, corner_radius=10,
            fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(size=14, weight="bold"),
            command=self.checkout
        )
        self.checkout_btn.grid(row=3, column=0, padx=12, pady=(0, 12), sticky="ew")

    def add_to_cart(self, item, plate_type):
        price = item['price_full'] if plate_type in ('Full', 'Single') else item['price_half']
        for cart_item in self.cart:
            if cart_item['item_id'] == item['id'] and cart_item['plate_type'] == plate_type:
                cart_item['quantity'] += 1
                cart_item['total'] = cart_item['quantity'] * cart_item['price']
                self.load_cart_widgets()
                self.update_totals()
                return

        self.cart.append({'item_id': item['id'], 'name': item['name'], 'plate_type': plate_type, 'price': price, 'quantity': 1, 'total': price})
        self.load_cart_widgets()
        self.update_totals()

    def update_quantity(self, idx, amount):
        self.cart[idx]['quantity'] += amount
        if self.cart[idx]['quantity'] <= 0:
            self.cart.pop(idx)
        else:
            self.cart[idx]['total'] = self.cart[idx]['quantity'] * self.cart[idx]['price']
        self.load_cart_widgets()
        self.update_totals()

    def load_cart_widgets(self):
        for widget in self.cart_scroll.winfo_children():
            widget.destroy()

        for idx, cart_item in enumerate(self.cart):
            item_frame = ctk.CTkFrame(self.cart_scroll, fg_color="#f8fafc", corner_radius=8, border_width=1, border_color="#e2e8f0")
            item_frame.pack(fill="x", pady=3)

            type_suffix = f" ({cart_item['plate_type']})" if cart_item['plate_type'] != 'Single' else ""
            name_lbl = ctk.CTkLabel(item_frame, text=f"{cart_item['name']}{type_suffix}", font=ctk.CTkFont(size=12, weight="bold"), text_color="#0f172a")
            name_lbl.pack(side="left", padx=8, pady=6)

            ops_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            ops_frame.pack(side="right", padx=6)

            ctk.CTkLabel(ops_frame, text=f"₹{cart_item['total']:.2f}", font=ctk.CTkFont(size=12, weight="bold"), text_color="#1b4332").pack(side="right", padx=6)

            ctk.CTkButton(ops_frame, text="-", width=20, height=20, corner_radius=4, fg_color="#fee2e2", text_color="#dc2626", command=lambda i=idx: self.update_quantity(i, -1)).pack(side="left", padx=1)
            ctk.CTkLabel(ops_frame, text=str(cart_item['quantity']), font=ctk.CTkFont(size=11, weight="bold")).pack(side="left", padx=4)
            ctk.CTkButton(ops_frame, text="+", width=20, height=20, corner_radius=4, fg_color="#dcfce7", text_color="#16a34a", command=lambda i=idx: self.update_quantity(i, 1)).pack(side="left", padx=1)

    def calculate_subtotal(self):
        return sum(item['total'] for item in self.cart)

    def update_totals(self):
        subtotal = self.calculate_subtotal()
        self.subtotal_lbl.configure(text=f"₹{subtotal:.2f}")
        self.net_total_lbl.configure(text=f"₹{subtotal:.2f}")

    def checkout(self):
        name = self.cust_name.get().strip() or "Walk-in Customer"
        phone = self.cust_phone.get().strip()
        address = self.cust_address.get().strip() or "Dine-In"

        if not self.cart:
            messagebox.showerror("Error", "Cart is empty.")
            return

        subtotal = self.calculate_subtotal()
        date_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            order_uuid = database.new_id()
            order_number = self.current_order_number
            cursor.execute("""
            INSERT INTO orders (id, order_number, customer_name, customer_phone, customer_address, subtotal, discount, total, date_time, payment_method)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (order_uuid, order_number, name, phone, address, subtotal, 0, subtotal, date_time_str, "Pending"))

            database.record_change(cursor, 'orders', order_uuid, 'INSERT', database.row_as_dict(cursor, 'orders', order_uuid))

            for item in self.cart:
                order_item_id = database.new_id()
                cursor.execute("""
                INSERT INTO order_items (id, order_id, item_id, plate_type, quantity, price, total)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (order_item_id, order_uuid, item['item_id'], item['plate_type'], item['quantity'], item['price'], item['total']))

                database.record_change(cursor, 'order_items', order_item_id, 'INSERT', database.row_as_dict(cursor, 'order_items', order_item_id))

            conn.commit()

            receipt_text = self.build_receipt_text(order_number, name, phone, address, date_time_str, subtotal, list(self.cart))
            receipt_path = self.save_receipt_file(order_number, receipt_text)
            self.show_receipt_window(order_number, receipt_text, receipt_path)

            self.cart = []
            self.cust_name.delete(0, 'end')
            self.cust_phone.delete(0, 'end')
            self.cust_address.delete(0, 'end')
            self.load_cart_widgets()
            self.update_totals()
            self.current_order_number = self.get_next_order_number()
            self.order_num_lbl.configure(text=f"Order #{self.current_order_number:03d}")

        except Exception as e:
            conn.rollback()
            messagebox.showerror("Database Error", f"Failed: {e}")
        finally:
            conn.close()

    def build_receipt_text(self, order_number, name, phone, address, date_time, subtotal, cart_items):
        width = 42
        lines = []
        lines.append("=" * width)
        lines.append("FARM TO PLATE".center(width))
        lines.append("Fresh Kitchen Suite".center(width))
        lines.append("=" * width)
        lines.append(f"Order #: {order_number:04d}")
        lines.append(f"Date/Time: {date_time}")
        lines.append("Payment: Pending (to be collected)")
        lines.append("-" * width)
        lines.append(f"Customer: {name}")
        if phone:
            lines.append(f"Phone: {phone}")
        lines.append(f"Address/Table: {address}")
        lines.append("-" * width)
        lines.append(f"{'ITEM':<24}{'QTY':>6}{'AMOUNT':>12}")
        lines.append("-" * width)
        for item in cart_items:
            type_suffix = f" ({item['plate_type']})" if item['plate_type'] != 'Single' else ""
            item_name = f"{item['name']}{type_suffix}"
            if len(item_name) > 24:
                item_name = item_name[:21] + "..."
            lines.append(f"{item_name:<24}{item['quantity']:>6}{item['total']:>12.2f}")
        lines.append("-" * width)
        lines.append(f"{'Subtotal:':<30}{subtotal:>12.2f}")
        lines.append(f"{'GRAND TOTAL:':<30}{subtotal:>12.2f}")
        lines.append("=" * width)
        lines.append("Thank you for your order!".center(width))
        lines.append("=" * width)
        return "\n".join(lines)

    def save_receipt_file(self, order_number, receipt_text):
        receipts_dir = os.path.join(database.BASE_DIR, "Receipts")
        os.makedirs(receipts_dir, exist_ok=True)
        file_path = os.path.join(receipts_dir, f"Order_{order_number:04d}_Receipt.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(receipt_text)
        return file_path

    def print_receipt_file(self, receipt_path):
        try:
            os.startfile(receipt_path, "print")
        except Exception as e:
            messagebox.showerror(
                "Print Error",
                f"Could not send the receipt to the printer:\n{e}\n\n"
                f"The receipt is saved at:\n{receipt_path}"
            )

    def show_receipt_window(self, order_number, receipt_text, receipt_path):
        win = ctk.CTkToplevel(self)
        win.title(f"Bill Receipt - Order #{order_number:04d}")
        win.geometry("420x600")
        win.configure(fg_color="#ffffff")
        win.grab_set()

        win.grid_columnconfigure(0, weight=1)
        win.grid_rowconfigure(0, weight=1)

        textbox = ctk.CTkTextbox(win, font=("Courier New", 12), fg_color="#f8fafc", text_color="#0f172a", corner_radius=12)
        textbox.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        textbox.insert("1.0", receipt_text)
        textbox.configure(state="disabled")

        btn_frame = ctk.CTkFrame(win, fg_color="transparent")
        btn_frame.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="ew")
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkButton(
            btn_frame, text="🖨️  Print Receipt", height=40, corner_radius=10,
            fg_color="#16a34a", hover_color="#15803d", font=ctk.CTkFont(size=13, weight="bold"),
            command=lambda: self.print_receipt_file(receipt_path)
        ).grid(row=0, column=0, padx=(0, 5), sticky="ew")

        ctk.CTkButton(
            btn_frame, text="Close", height=40, corner_radius=10,
            fg_color="#e2e8f0", text_color="#334155", hover_color="#cbd5e1", font=ctk.CTkFont(size=13, weight="bold"),
            command=win.destroy
        ).grid(row=0, column=1, padx=(5, 0), sticky="ew")

        messagebox.showinfo("Order Placed", f"Order #{order_number} saved successfully. Receipt is ready to print.", parent=win)