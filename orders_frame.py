import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import os
from PIL import Image, ImageEnhance
import database

PAID_METHODS = ("Cash", "UPI")


class OrdersFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path
        self.logo_path = logo_path
        self.status_filter = "All"

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.setup_background()

        self.container = ctk.CTkFrame(self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0")
        self.container.grid(row=0, column=0, sticky="nsew")
        self.container.grid_columnconfigure(0, weight=1)
        self.container.grid_rowconfigure(2, weight=1)

        self.setup_header()
        self.setup_list()

    def setup_background(self):
        if self.logo_path and os.path.exists(self.logo_path):
            try:
                bg_img = Image.open(self.logo_path).convert("RGBA")
                alpha = bg_img.split()[3]
                alpha = ImageEnhance.Brightness(alpha).enhance(0.30)
                bg_img.putalpha(alpha)

                ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(420, 420))
                self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
                self.bg_label.place(relx=0.5, rely=0.5, anchor="center")
            except Exception as e:
                print("Error setting Orders background:", e)

    def setup_header(self):
        header_row = ctk.CTkFrame(self.container, fg_color="transparent")
        header_row.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        header_row.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header_row, text="Orders", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b"
        ).grid(row=0, column=0, sticky="w")

        self.filter_combo = ctk.CTkComboBox(
            header_row, values=["All", "Pending", "Paid"], width=140, height=34, corner_radius=8,
            fg_color="#f8fafc", border_color="#cbd5e1", command=self.on_filter_change
        )
        self.filter_combo.set("All")
        self.filter_combo.grid(row=0, column=1, sticky="e")

    def on_filter_change(self, value):
        self.status_filter = value
        self.load_orders()

    def setup_list(self):
        self.scroll_frame = ctk.CTkScrollableFrame(self.container, fg_color="transparent")
        self.scroll_frame.grid(row=2, column=0, padx=15, pady=(0, 15), sticky="nsew")
        self.load_orders()

    def load_orders(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        sql = "SELECT * FROM orders WHERE deleted_at IS NULL"
        if self.status_filter == "Pending":
            sql += " AND (payment_method IS NULL OR payment_method NOT IN ('Cash', 'UPI'))"
        elif self.status_filter == "Paid":
            sql += " AND payment_method IN ('Cash', 'UPI')"
        sql += " ORDER BY order_number DESC"

        cursor.execute(sql)
        orders = [dict(r) for r in cursor.fetchall()]

        if not orders:
            ctk.CTkLabel(
                self.scroll_frame, text="No orders found.",
                font=ctk.CTkFont(size=13), text_color="#94a3b8"
            ).pack(pady=30)
            conn.close()
            return

        for order in orders:
            cursor.execute("""
                SELECT oi.quantity, oi.plate_type, i.name
                FROM order_items oi
                JOIN items i ON oi.item_id = i.id
                WHERE oi.order_id = ?
            """, (order['id'],))
            items = cursor.fetchall()
            self.render_order_card(order, items)

        conn.close()

    def render_order_card(self, order, items):
        is_paid = order['payment_method'] in PAID_METHODS

        card = ctk.CTkFrame(self.scroll_frame, corner_radius=12, fg_color="#f8fafc", border_width=1, border_color="#e2e8f0")
        card.pack(fill="x", pady=5, padx=2)
        card.grid_columnconfigure(0, weight=1)

        top_row = ctk.CTkFrame(card, fg_color="transparent")
        top_row.grid(row=0, column=0, sticky="ew", padx=15, pady=(12, 4))
        top_row.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            top_row, text=f"Order #{order['order_number']:03d}" if order['order_number'] else "Order",
            font=ctk.CTkFont(size=14, weight="bold"), text_color="#1b4332"
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkLabel(
            top_row, text=order['date_time'], font=ctk.CTkFont(size=11), text_color="#94a3b8"
        ).grid(row=0, column=1, sticky="e")

        cust_text = order['customer_name']
        if order['customer_phone']:
            cust_text += f"  •  {order['customer_phone']}"
        if order['customer_address']:
            cust_text += f"  •  {order['customer_address']}"
        ctk.CTkLabel(
            card, text=cust_text, font=ctk.CTkFont(size=12), text_color="#64748b", anchor="w"
        ).grid(row=1, column=0, sticky="ew", padx=15)

        item_text = ", ".join(
            f"{it['quantity']}x {it['name']}" + (f" ({it['plate_type']})" if it['plate_type'] != 'Single' else "")
            for it in items
        )
        ctk.CTkLabel(
            card, text=item_text, font=ctk.CTkFont(size=11), text_color="#334155", anchor="w", wraplength=600, justify="left"
        ).grid(row=2, column=0, sticky="ew", padx=15, pady=(4, 8))

        bottom_row = ctk.CTkFrame(card, fg_color="transparent")
        bottom_row.grid(row=3, column=0, sticky="ew", padx=15, pady=(0, 12))
        bottom_row.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            bottom_row, text=f"₹{order['total']:.2f}", font=ctk.CTkFont(size=15, weight="bold"), text_color="#1e293b"
        ).grid(row=0, column=0, sticky="w")

        actions = ctk.CTkFrame(bottom_row, fg_color="transparent")
        actions.grid(row=0, column=1, sticky="e")

        if is_paid:
            icon = "💵" if order['payment_method'] == "Cash" else "📱"
            ctk.CTkLabel(
                actions, text=f"{icon} Paid via {order['payment_method']}",
                font=ctk.CTkFont(size=12, weight="bold"), text_color="#16a34a"
            ).pack(side="left", padx=(0, 8))
            ctk.CTkButton(
                actions, text="Change", width=70, height=28, corner_radius=6,
                fg_color="transparent", text_color="#64748b", hover_color="#e2e8f0",
                border_width=1, border_color="#cbd5e1", font=ctk.CTkFont(size=11),
                command=lambda o=order: self.change_payment_prompt(o)
            ).pack(side="left")
        else:
            ctk.CTkLabel(
                actions, text="⏳ Pending", font=ctk.CTkFont(size=12, weight="bold"), text_color="#d97706"
            ).pack(side="left", padx=(0, 8))
            ctk.CTkButton(
                actions, text="💵 Cash", width=80, height=30, corner_radius=6,
                fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(size=11, weight="bold"),
                command=lambda o=order: self.mark_paid(o['id'], "Cash")
            ).pack(side="left", padx=2)
            ctk.CTkButton(
                actions, text="📱 UPI", width=80, height=30, corner_radius=6,
                fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(size=11, weight="bold"),
                command=lambda o=order: self.mark_paid(o['id'], "UPI")
            ).pack(side="left", padx=2)

    def change_payment_prompt(self, order):
        other = "UPI" if order['payment_method'] == "Cash" else "Cash"
        if messagebox.askyesno("Change Payment Method", f"Change payment method for Order #{order['order_number']} to {other}?"):
            self.mark_paid(order['id'], other)

    def mark_paid(self, order_id, method):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        now = database.now_iso()
        cursor.execute("UPDATE orders SET payment_method = ?, updated_at = ? WHERE id = ?", (method, now, order_id))
        database.record_change(cursor, 'orders', order_id, 'UPDATE', database.row_as_dict(cursor, 'orders', order_id))
        conn.commit()
        conn.close()
        self.load_orders()
