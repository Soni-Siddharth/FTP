import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import os
from PIL import Image
from datetime import datetime
import database

class POSFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path
        self.cart = [] # List of dict: {item_id, name, plate_type, price, quantity, total}
        self.current_order_number = self.get_next_order_number()

        # Grid config
        self.grid_columnconfigure(0, weight=3, minsize=500) # Left: Customer info & Item list
        self.grid_columnconfigure(1, weight=2, minsize=350) # Right: Cart & Checkout
        self.grid_rowconfigure(0, weight=1)

        # Left Container
        self.left_container = ctk.CTkFrame(self, fg_color="transparent")
        self.left_container.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
        self.left_container.grid_columnconfigure(0, weight=1)
        self.left_container.grid_rowconfigure(0, weight=0) # Customer form
        self.left_container.grid_rowconfigure(1, weight=0) # Category tabs
        self.left_container.grid_rowconfigure(2, weight=1) # Item Grid

        self.setup_customer_details()
        self.setup_categories()
        self.setup_item_grid()

        # Right Container
        self.right_container = ctk.CTkFrame(self, corner_radius=15)
        self.right_container.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.right_container.grid_columnconfigure(0, weight=1)
        self.right_container.grid_rowconfigure(0, weight=0) # Cart header
        self.right_container.grid_rowconfigure(1, weight=1) # Cart list
        self.right_container.grid_rowconfigure(2, weight=0) # Total & Discount
        self.right_container.grid_rowconfigure(3, weight=0) # Checkout actions

        self.setup_cart()

    def get_next_order_number(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT seq FROM sqlite_sequence WHERE name='orders'")
        row = cursor.fetchone()
        conn.close()
        if row:
            return row[0] + 1
        return 1

    def setup_customer_details(self):
        cust_frame = ctk.CTkFrame(self.left_container, corner_radius=12)
        cust_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        # Grid inside Customer Details
        cust_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        # Title with Order Number
        self.order_num_label = ctk.CTkLabel(cust_frame, text=f"Order #{self.current_order_number}", font=ctk.CTkFont(size=18, weight="bold"), text_color="#321fdb")
        self.order_num_label.grid(row=0, column=0, columnspan=3, padx=15, pady=(10, 5), sticky="w")

        # Name
        ctk.CTkLabel(cust_frame, text="Customer Name:", font=ctk.CTkFont(weight="bold")).grid(row=1, column=0, padx=15, pady=(5, 0), sticky="w")
        self.cust_name = ctk.CTkEntry(cust_frame, placeholder_text="Name", height=32)
        self.cust_name.grid(row=2, column=0, padx=15, pady=(0, 10), sticky="ew")

        # Phone
        ctk.CTkLabel(cust_frame, text="Phone Number:", font=ctk.CTkFont(weight="bold")).grid(row=1, column=1, padx=15, pady=(5, 0), sticky="w")
        self.cust_phone = ctk.CTkEntry(cust_frame, placeholder_text="Phone", height=32)
        self.cust_phone.grid(row=2, column=1, padx=15, pady=(0, 10), sticky="ew")

        # Address
        ctk.CTkLabel(cust_frame, text="Delivery/Table Address:", font=ctk.CTkFont(weight="bold")).grid(row=1, column=2, padx=15, pady=(5, 0), sticky="w")
        self.cust_address = ctk.CTkEntry(cust_frame, placeholder_text="Address", height=32)
        self.cust_address.grid(row=2, column=2, padx=15, pady=(0, 10), sticky="ew")

    def setup_categories(self):
        self.cat_frame = ctk.CTkFrame(self.left_container, fg_color="transparent")
        self.cat_frame.grid(row=1, column=0, padx=10, pady=(5, 5), sticky="ew")
        
        self.selected_category = "All"
        self.cat_buttons = {}
        
        categories = ["All", "Indian Bread", "Main Course", "Paratha", "Starter", "Dessert", "Beverage"]
        for idx, cat in enumerate(categories):
            btn = ctk.CTkButton(
                self.cat_frame, 
                text=cat, 
                width=90, 
                height=32, 
                corner_radius=16,
                fg_color="#321fdb" if cat == "All" else "#2b2b2b",
                text_color="white",
                command=lambda c=cat: self.select_category(c)
            )
            btn.grid(row=0, column=idx, padx=5, pady=5)
            self.cat_buttons[cat] = btn

    def select_category(self, category):
        self.selected_category = category
        for cat, btn in self.cat_buttons.items():
            if cat == category:
                btn.configure(fg_color="#321fdb")
            else:
                btn.configure(fg_color="#2b2b2b")
        self.load_items()

    def setup_item_grid(self):
        self.grid_scroll = ctk.CTkScrollableFrame(self.left_container, fg_color="transparent")
        self.grid_scroll.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
        self.load_items()

    def load_items(self):
        # Clear existing items
        for widget in self.grid_scroll.winfo_children():
            widget.destroy()

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        if self.selected_category == "All":
            cursor.execute("SELECT * FROM items ORDER BY category, name")
        else:
            cursor.execute("SELECT * FROM items WHERE category = ? ORDER BY name", (self.selected_category,))
        
        items = cursor.fetchall()
        conn.close()

        # Grid system: 3 columns
        num_columns = 3
        self.grid_scroll.grid_columnconfigure(list(range(num_columns)), weight=1, minsize=140)

        for idx, row in enumerate(items):
            item = dict(row)
            r = idx // num_columns
            c = idx % num_columns

            card = ctk.CTkFrame(self.grid_scroll, corner_radius=10, height=210)
            card.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
            card.grid_propagate(False)

            # Item Image
            img_label = ctk.CTkLabel(card, text="", height=90, fg_color="#1d1d1d", corner_radius=8)
            img_label.pack(fill="x", padx=8, pady=(8, 4))
            
            if item['image_path']:
                abs_path = os.path.join(os.path.dirname(self.db_path), item['image_path'])
                if os.path.exists(abs_path):
                    try:
                        img = Image.open(abs_path)
                        img.thumbnail((150, 90))
                        ctk_img = ctk.CTkImage(light_image=img, size=(150, 90))
                        img_label.configure(image=ctk_img)
                        img_label._image = ctk_img
                    except Exception as e:
                        print("Error loading grid image:", e)

            # Title
            title_lbl = ctk.CTkLabel(card, text=item['name'], font=ctk.CTkFont(size=14, weight="bold"))
            title_lbl.pack(anchor="w", padx=8)

            # Prices & Add Buttons
            btn_frame = ctk.CTkFrame(card, fg_color="transparent")
            btn_frame.pack(fill="x", padx=8, pady=(5, 5))

            if item['has_half_price']:
                btn_frame.grid_columnconfigure(0, weight=1)
                btn_frame.grid_columnconfigure(1, weight=1)
                
                full_lbl = ctk.CTkLabel(btn_frame, text=f"F: ₹{item['price_full']}", font=ctk.CTkFont(size=11, weight="bold"))
                full_lbl.grid(row=0, column=0, sticky="w")
                
                half_lbl = ctk.CTkLabel(btn_frame, text=f"H: ₹{item['price_half']}", font=ctk.CTkFont(size=11, weight="bold"))
                half_lbl.grid(row=0, column=1, sticky="w")

                f_btn = ctk.CTkButton(btn_frame, text="+ Full", height=24, font=ctk.CTkFont(size=11), fg_color="#2eb85c", hover_color="#229949", command=lambda i=item: self.add_to_cart(i, 'Full'))
                f_btn.grid(row=1, column=0, padx=(0, 2), pady=2, sticky="ew")

                h_btn = ctk.CTkButton(btn_frame, text="+ Half", height=24, font=ctk.CTkFont(size=11), fg_color="#f9b115", hover_color="#d8960b", command=lambda i=item: self.add_to_cart(i, 'Half'))
                h_btn.grid(row=1, column=1, padx=(2, 0), pady=2, sticky="ew")
            else:
                price_lbl = ctk.CTkLabel(btn_frame, text=f"₹{item['price_full']:.2f}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#2eb85c")
                price_lbl.pack(side="left")

                add_btn = ctk.CTkButton(btn_frame, text="+ Add", height=24, width=65, fg_color="#321fdb", hover_color="#2215a3", command=lambda i=item: self.add_to_cart(i, 'Single'))
                add_btn.pack(side="right")

    def setup_cart(self):
        # Cart Header
        ctk.CTkLabel(self.right_container, text="Current Order Cart", font=ctk.CTkFont(size=18, weight="bold")).grid(row=0, column=0, padx=15, pady=15, sticky="w")

        # Cart Scroll Frame
        self.cart_scroll = ctk.CTkScrollableFrame(self.right_container, fg_color="transparent")
        self.cart_scroll.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")

        # Checkout & Calculations Frame
        calc_frame = ctk.CTkFrame(self.right_container, fg_color="transparent")
        calc_frame.grid(row=2, column=0, padx=15, pady=10, sticky="ew")
        calc_frame.grid_columnconfigure(0, weight=1)
        calc_frame.grid_columnconfigure(1, weight=1)

        # Subtotal
        ctk.CTkLabel(calc_frame, text="Subtotal:", font=ctk.CTkFont(size=14)).grid(row=0, column=0, sticky="w")
        self.subtotal_lbl = ctk.CTkLabel(calc_frame, text="₹0.00", font=ctk.CTkFont(size=14, weight="bold"))
        self.subtotal_lbl.grid(row=0, column=1, sticky="e")

        # Discount
        ctk.CTkLabel(calc_frame, text="Discount:", font=ctk.CTkFont(size=14)).grid(row=1, column=0, sticky="w", pady=(5, 0))
        
        disc_input_frame = ctk.CTkFrame(calc_frame, fg_color="transparent")
        disc_input_frame.grid(row=1, column=1, sticky="e", pady=(5, 0))
        
        self.discount_entry = ctk.CTkEntry(disc_input_frame, placeholder_text="0", width=60, height=26)
        self.discount_entry.pack(side="left", padx=(0, 5))
        self.discount_entry.bind("<KeyRelease>", lambda e: self.update_totals())

        self.discount_type = ctk.CTkComboBox(disc_input_frame, values=["%", "₹"], width=50, height=26, command=lambda v: self.update_totals())
        self.discount_type.pack(side="right")
        self.discount_type.set("%")

        # Net Total
        ctk.CTkLabel(calc_frame, text="Net Total:", font=ctk.CTkFont(size=16, weight="bold")).grid(row=2, column=0, sticky="w", pady=(10, 0))
        self.net_total_lbl = ctk.CTkLabel(calc_frame, text="₹0.00", font=ctk.CTkFont(size=18, weight="bold"), text_color="#321fdb")
        self.net_total_lbl.grid(row=2, column=1, sticky="e", pady=(10, 0))

        # Bottom Actions
        actions_frame = ctk.CTkFrame(self.right_container, fg_color="transparent")
        actions_frame.grid(row=3, column=0, padx=15, pady=(5, 15), sticky="ew")
        actions_frame.grid_columnconfigure(0, weight=1)

        self.checkout_btn = ctk.CTkButton(actions_frame, text="Place Order & Print Bill", height=45, fg_color="#2eb85c", hover_color="#229949", font=ctk.CTkFont(size=16, weight="bold"), command=self.checkout)
        self.checkout_btn.grid(row=0, column=0, sticky="ew")

        self.clear_btn = ctk.CTkButton(actions_frame, text="Clear Order", height=32, fg_color="#e55353", hover_color="#d93737", command=self.clear_order)
        self.clear_btn.grid(row=1, column=0, pady=(10, 0), sticky="ew")

    def add_to_cart(self, item, plate_type):
        price = item['price_full'] if plate_type in ('Full', 'Single') else item['price_half']
        
        # Check if item with this plate type is already in cart
        for cart_item in self.cart:
            if cart_item['item_id'] == item['id'] and cart_item['plate_type'] == plate_type:
                cart_item['quantity'] += 1
                cart_item['total'] = cart_item['quantity'] * cart_item['price']
                self.load_cart_widgets()
                self.update_totals()
                return

        self.cart.append({
            'item_id': item['id'],
            'name': item['name'],
            'plate_type': plate_type,
            'price': price,
            'quantity': 1,
            'total': price
        })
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
            item_frame = ctk.CTkFrame(self.cart_scroll, fg_color="#2b2b2b" if idx % 2 == 0 else "#232323", corner_radius=6)
            item_frame.pack(fill="x", pady=2, padx=2)

            type_suffix = f" ({cart_item['plate_type']})" if cart_item['plate_type'] != 'Single' else ""
            name_lbl = ctk.CTkLabel(item_frame, text=f"{cart_item['name']}{type_suffix}", font=ctk.CTkFont(size=12, weight="bold"), anchor="w")
            name_lbl.pack(side="left", padx=8, pady=5)

            # Operations Panel
            ops_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
            ops_frame.pack(side="right", padx=8)

            price_lbl = ctk.CTkLabel(ops_frame, text=f"₹{cart_item['total']:.2f}", font=ctk.CTkFont(size=12, weight="bold"))
            price_lbl.pack(side="right", padx=(10, 0))

            btn_sub = ctk.CTkButton(ops_frame, text="-", width=20, height=20, fg_color="#e55353", hover_color="#d93737", command=lambda idx=idx: self.update_quantity(idx, -1))
            btn_sub.pack(side="left", padx=2)

            qty_lbl = ctk.CTkLabel(ops_frame, text=str(cart_item['quantity']), font=ctk.CTkFont(size=12))
            qty_lbl.pack(side="left", padx=5)

            btn_add = ctk.CTkButton(ops_frame, text="+", width=20, height=20, fg_color="#2eb85c", hover_color="#229949", command=lambda idx=idx: self.update_quantity(idx, 1))
            btn_add.pack(side="left", padx=2)

    def calculate_subtotal(self):
        return sum(item['total'] for item in self.cart)

    def update_totals(self, *args):
        subtotal = self.calculate_subtotal()
        self.subtotal_lbl.configure(text=f"₹{subtotal:.2f}")

        discount_val = 0.0
        discount_str = self.discount_entry.get().strip()
        if discount_str:
            try:
                discount_val = float(discount_str)
            except ValueError:
                pass

        disc_type = self.discount_type.get()
        if disc_type == "%":
            total_discount = (discount_val / 100.0) * subtotal
        else:
            total_discount = discount_val

        # Bound check
        total_discount = min(total_discount, subtotal)
        total_discount = max(total_discount, 0)

        net_total = subtotal - total_discount
        self.net_total_lbl.configure(text=f"₹{net_total:.2f}")

    def clear_order(self):
        self.cart = []
        self.load_cart_widgets()
        self.cust_name.delete(0, 'end')
        self.cust_phone.delete(0, 'end')
        self.cust_address.delete(0, 'end')
        self.discount_entry.delete(0, 'end')
        self.update_totals()

    def checkout(self):
        name = self.cust_name.get().strip()
        phone = self.cust_phone.get().strip()
        address = self.cust_address.get().strip()

        if not name or not phone or not address:
            messagebox.showerror("Error", "Please fill in all customer details.")
            return

        if not self.cart:
            messagebox.showerror("Error", "Cart is empty. Please add items to place an order.")
            return

        subtotal = self.calculate_subtotal()
        
        discount_val = 0.0
        discount_str = self.discount_entry.get().strip()
        if discount_str:
            try:
                discount_val = float(discount_str)
            except ValueError:
                pass

        disc_type = self.discount_type.get()
        if disc_type == "%":
            total_discount = (discount_val / 100.0) * subtotal
        else:
            total_discount = discount_val
        total_discount = min(total_discount, subtotal)

        total = subtotal - total_discount
        date_time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Save to SQLite database
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            # 1. Insert Order
            cursor.execute("""
            INSERT INTO orders (customer_name, customer_phone, customer_address, subtotal, discount, total, date_time)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (name, phone, address, subtotal, total_discount, total, date_time_str))
            
            order_id = cursor.lastrowid

            # 2. Insert Order Items
            for item in self.cart:
                cursor.execute("""
                INSERT INTO order_items (order_id, item_id, plate_type, quantity, price, total)
                VALUES (?, ?, ?, ?, ?, ?)
                """, (order_id, item['item_id'], item['plate_type'], item['quantity'], item['price'], item['total']))

            conn.commit()
            
            # Show Receipt Modal
            self.show_receipt_window(order_id, name, phone, address, date_time_str, subtotal, total_discount, total)

            # Reset fields for next order
            self.clear_order()
            self.current_order_number = self.get_next_order_number()
            self.order_num_label.configure(text=f"Order #{self.current_order_number}")

        except Exception as e:
            conn.rollback()
            messagebox.showerror("Database Error", f"Failed to save order: {e}")
        finally:
            conn.close()

    def show_receipt_window(self, order_id, name, phone, address, date_time, subtotal, discount, total):
        receipt_win = ctk.CTkToplevel(self)
        receipt_win.title(f"Bill Receipt - Order #{order_id}")
        receipt_win.geometry("400x600")
        receipt_win.resizable(False, False)
        # Ensure it stays on top
        receipt_win.grab_set()

        receipt_win.grid_columnconfigure(0, weight=1)
        receipt_win.grid_rowconfigure(0, weight=1)
        receipt_win.grid_rowconfigure(1, weight=0)

        # Receipt Content Generation
        receipt_text = f"""
========================================
            CLOUD KITCHEN
========================================
Order Number: #{order_id}
Date/Time: {date_time}
----------------------------------------
CUSTOMER DETAILS:
Name: {name}
Phone: {phone}
Address: {address}
----------------------------------------
ITEMS ORDERED:
"""
        for item in self.cart:
            plate_info = f"({item['plate_type']})" if item['plate_type'] != 'Single' else ""
            item_row = f"{item['name']} {plate_info}"
            qty_price = f"{item['quantity']} x ₹{item['price']:.2f}"
            receipt_text += f"{item_row:<26} {qty_price:>12}\n"

        receipt_text += f"""----------------------------------------
Subtotal:                        ₹{subtotal:>7.2f}
Discount:                        ₹{discount:>7.2f}
========================================
GRAND TOTAL:                     ₹{total:>7.2f}
========================================
       Thank you for your order!
========================================
"""

        # Scrollable textbox to show the receipt
        textbox = ctk.CTkTextbox(receipt_win, font=("Courier", 12))
        textbox.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        textbox.insert("1.0", receipt_text)
        textbox.configure(state="disabled")

        # Action Buttons
        btn_frame = ctk.CTkFrame(receipt_win, fg_color="transparent")
        btn_frame.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="ew")
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        def print_simulate():
            # Save receipt to text file as simulation of print
            file_name = f"Order_{order_id}_Receipt.txt"
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(receipt_text)
            messagebox.showinfo("Receipt Printed", f"Receipt simulation completed. Saved receipt to {file_name}")
            receipt_win.destroy()

        print_btn = ctk.CTkButton(btn_frame, text="Print Receipt", fg_color="#2eb85c", hover_color="#229949", command=print_simulate)
        print_btn.grid(row=0, column=0, padx=(0, 5), sticky="ew")

        close_btn = ctk.CTkButton(btn_frame, text="Close", fg_color="#e55353", hover_color="#d93737", command=receipt_win.destroy)
        close_btn.grid(row=0, column=1, padx=(5, 0), sticky="ew")
