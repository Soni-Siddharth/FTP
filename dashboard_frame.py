# # # import customtkinter as ctk
# # # import sqlite3
# # # import database

# # # class DashboardFrame(ctk.CTkFrame):
# # #     def __init__(self, parent, db_path=database.DB_PATH):
# # #         super().__init__(parent, fg_color="transparent")
# # #         self.db_path = db_path

# # #         self.grid_columnconfigure((0, 1, 2), weight=1)
# # #         self.grid_rowconfigure(0, weight=0)
# # #         self.grid_rowconfigure(1, weight=1)

# # #         self.setup_kpis()
# # #         self.setup_analytics()

# # #     def setup_kpis(self):
# # #         # KPI 1: Revenue Card
# # #         self.rev_card = self.create_card(0, "💵 Total Revenue", "₹0.00", "#10b981")
# # #         # KPI 2: Total Orders Card
# # #         self.orders_card = self.create_card(1, "🛒 Total Orders", "0", "#3b82f6")
# # #         # KPI 3: Tiffin Subscribers
# # #         self.tiffin_card = self.create_card(2, "🍱 Active Tiffins", "0", "#8b5cf6")

# # #     def create_card(self, col, title, value, accent_color):
# # #         card = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
# # #         card.grid(row=0, column=col, padx=8, pady=(0, 15), sticky="ew")
        
# # #         lbl_title = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=13, weight="bold"), text_color="#64748b")
# # #         lbl_title.pack(anchor="w", padx=16, pady=(16, 4))

# # #         lbl_val = ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=24, weight="bold"), text_color=accent_color)
# # #         lbl_val.pack(anchor="w", padx=16, pady=(0, 16))
# # #         return lbl_val

# # #     def setup_analytics(self):
# # #         self.chart_frame = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
# # #         self.chart_frame.grid(row=1, column=0, columnspan=3, sticky="nsew", padx=8)

# # #         lbl = ctk.CTkLabel(self.chart_frame, text="📊 Analytics Overview & Performance", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1e293b")
# # #         lbl.pack(anchor="w", padx=20, pady=20)

# # #     def load_data(self):
# # #         conn = sqlite3.connect(self.db_path)
# # #         cursor = conn.cursor()

# # #         # Fetch Revenue & Order Totals
# # #         cursor.execute("SELECT SUM(total), COUNT(id) FROM orders")
# # #         row = cursor.fetchone()
# # #         rev = row[0] if row[0] else 0.0
# # #         orders_cnt = row[1] if row[1] else 0

# # #         # Fetch Active Tiffin Subscribers
# # #         cursor.execute("SELECT COUNT(id) FROM tiffin_subscriptions WHERE status='Active'")
# # #         tiffin_cnt = cursor.fetchone()[0]

# # #         conn.close()

# # #         self.rev_card.configure(text=f"₹{rev:,.2f}")
# # #         self.orders_card.configure(text=str(orders_cnt))
# # #         self.tiffin_card.configure(text=str(tiffin_cnt))

# # import customtkinter as ctk
# # import sqlite3
# # import database

# # class DashboardFrame(ctk.CTkFrame):
# #     def __init__(self, parent, db_path=database.DB_PATH):
# #         super().__init__(parent, fg_color="transparent")
# #         self.db_path = db_path

# #         self.grid_columnconfigure((0, 1, 2), weight=1)
# #         self.grid_rowconfigure(0, weight=0)
# #         self.grid_rowconfigure(1, weight=1)

# #         self.setup_kpis()
# #         self.setup_analytics()

# #     def setup_kpis(self):
# #         # KPI 1: Revenue Card
# #         self.rev_card = self.create_card(0, "💵 Total Revenue", "₹0.00", "#10b981")
# #         # KPI 2: Total Orders Card
# #         self.orders_card = self.create_card(1, "🛒 Total Orders", "0", "#3b82f6")
# #         # KPI 3: Tiffin Subscribers
# #         self.tiffin_card = self.create_card(2, "🍱 Active Tiffins", "0", "#8b5cf6")

# #     def create_card(self, col, title, value, accent_color):
# #         card = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
# #         card.grid(row=0, column=col, padx=8, pady=(0, 15), sticky="ew")
        
# #         lbl_title = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=13, weight="bold"), text_color="#64748b")
# #         lbl_title.pack(anchor="w", padx=16, pady=(16, 4))

# #         lbl_val = ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=24, weight="bold"), text_color=accent_color)
# #         lbl_val.pack(anchor="w", padx=16, pady=(0, 16))
# #         return lbl_val

# #     def setup_analytics(self):
# #         self.chart_frame = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
# #         self.chart_frame.grid(row=1, column=0, columnspan=3, sticky="nsew", padx=8)

# #         lbl = ctk.CTkLabel(self.chart_frame, text="📊 Analytics Overview & Performance", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1e293b")
# #         lbl.pack(anchor="w", padx=20, pady=20)

# #     def load_data(self):
# #         conn = sqlite3.connect(self.db_path)
# #         cursor = conn.cursor()

# #         # Fetch Revenue & Order Totals using COUNT(*)
# #         cursor.execute("SELECT SUM(total), COUNT(*) FROM orders")
# #         row = cursor.fetchone()
# #         rev = row[0] if row[0] else 0.0
# #         orders_cnt = row[1] if row[1] else 0

# #         # Fetch Active Tiffin Subscribers
# #         cursor.execute("SELECT COUNT(*) FROM tiffin_subscriptions WHERE status='Active'")
# #         tiffin_cnt = cursor.fetchone()[0]

# #         conn.close()

# #         self.rev_card.configure(text=f"₹{rev:,.2f}")
# #         self.orders_card.configure(text=str(orders_cnt))
# #         self.tiffin_card.configure(text=str(tiffin_cnt))

# import customtkinter as ctk
# import sqlite3
# import os
# from PIL import Image, ImageEnhance
# import database

# import matplotlib
# matplotlib.use("TkAgg")
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import matplotlib.pyplot as plt

# class DashboardFrame(ctk.CTkFrame):
#     def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
#         super().__init__(parent, fg_color="transparent")
#         self.db_path = db_path
#         self.logo_path = logo_path

#         self.grid_columnconfigure((0, 1, 2, 3), weight=1)
#         self.grid_rowconfigure(0, weight=0)
#         self.grid_rowconfigure(1, weight=1)

#         self.setup_background()
#         self.setup_kpis()
#         self.setup_analytics()

#     def setup_background(self):
#         if self.logo_path and os.path.exists(self.logo_path):
#             try:
#                 bg_img = Image.open(self.logo_path).convert("RGBA")
#                 alpha = bg_img.split()[3]
#                 alpha = ImageEnhance.Brightness(alpha).enhance(0.30)
#                 bg_img.putalpha(alpha)

#                 ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(450, 450))
#                 self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
#                 self.bg_label.place(relx=0.5, rely=0.5, anchor="center")
#             except Exception as e:
#                 print("Error setting wallpaper:", e)

#     def setup_kpis(self):
#         self.rev_card = self.create_card(0, "💵 Total Revenue", "₹0.00", "#10b981")
#         self.orders_card = self.create_card(1, "🛒 Total Orders", "0", "#3b82f6")
#         self.cash_upi_card = self.create_card(2, "💳 Cash vs UPI", "💵 0 | 📱 0", "#16a34a")
#         self.tiffin_card = self.create_card(3, "🍱 Active Tiffins", "0", "#8b5cf6")

#     def create_card(self, col, title, value, accent_color):
#         card = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
#         card.grid(row=0, column=col, padx=6, pady=(0, 15), sticky="ew")

#         lbl_title = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=12, weight="bold"), text_color="#64748b")
#         lbl_title.pack(anchor="w", padx=14, pady=(14, 4))

#         lbl_val = ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=20, weight="bold"), text_color=accent_color)
#         lbl_val.pack(anchor="w", padx=14, pady=(0, 14))
#         return lbl_val

#     def setup_analytics(self):
#         self.chart_frame = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
#         self.chart_frame.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=6)

#         header_lbl = ctk.CTkLabel(self.chart_frame, text="📊 Analytics Overview & Performance", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1e293b")
#         header_lbl.pack(anchor="w", padx=20, pady=(15, 5))

#         self.analytics_container = ctk.CTkFrame(self.chart_frame, fg_color="transparent")
#         self.analytics_container.pack(fill="both", expand=True, padx=15, pady=10)

#     def load_data(self):
#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()

#         # KPIs Queries
#         cursor.execute("SELECT SUM(total), COUNT(*) FROM orders")
#         row = cursor.fetchone()
#         rev = row[0] if row[0] else 0.0
#         orders_cnt = row[1] if row[1] else 0

#         # Cash vs UPI Analysis
#         cursor.execute("SELECT payment_method, COUNT(*), SUM(total) FROM orders GROUP BY payment_method")
#         pay_rows = cursor.fetchall()
#         pay_summary = {"Cash": 0, "UPI": 0}
#         for pr in pay_rows:
#             if pr[0] in pay_summary:
#                 pay_summary[pr[0]] = pr[1]

#         cursor.execute("SELECT COUNT(*) FROM tiffin_subscriptions WHERE status='Active'")
#         tiffin_cnt = cursor.fetchone()[0]

#         self.rev_card.configure(text=f"₹{rev:,.2f}")
#         self.orders_card.configure(text=str(orders_cnt))
#         self.cash_upi_card.configure(text=f"💵 {pay_summary['Cash']} | 📱 {pay_summary['UPI']}")
#         self.tiffin_card.configure(text=str(tiffin_cnt))

#         # Chart Render
#         for w in self.analytics_container.winfo_children():
#             w.destroy()

#         cursor.execute("""
#             SELECT i.name, SUM(oi.quantity) as qty 
#             FROM order_items oi 
#             JOIN items i ON oi.item_id = i.id 
#             GROUP BY i.id 
#             ORDER BY qty DESC 
#             LIMIT 5
#         """)
#         items_data = cursor.fetchall()
#         conn.close()

#         fig, ax = plt.subplots(figsize=(8, 3.5), dpi=100)
#         fig.patch.set_facecolor('#ffffff')
#         ax.set_facecolor('#ffffff')

#         if items_data:
#             names = [item[0] for item in items_data]
#             qtys = [item[1] for item in items_data]
#             bars = ax.barh(names, qtys, color='#1b4332', height=0.55)
#             ax.invert_yaxis()
#             ax.set_title("Top Selling Food Items", fontsize=12, fontweight='bold', color='#1e293b')
#             ax.spines['top'].set_visible(False)
#             ax.spines['right'].set_visible(False)
#             ax.spines['left'].set_color('#e2e8f0')
#             ax.spines['bottom'].set_color('#e2e8f0')
#             ax.tick_params(colors='#64748b', labelsize=10)
#         else:
#             ax.text(0.5, 0.5, "No order analytics logged yet.", horizontalalignment='center', verticalalignment='center', fontsize=12, color='#94a3b8')
#             ax.axis('off')

#         fig.tight_layout()
#         canvas = FigureCanvasTkAgg(fig, master=self.analytics_container)
#         canvas.draw()
#         canvas.get_tk_widget().pack(fill="both", expand=True)


import customtkinter as ctk
import sqlite3
import os
from PIL import Image, ImageEnhance
from datetime import datetime
import database

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

class DashboardFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH, logo_path=None):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path
        self.logo_path = logo_path

        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)

        self.setup_background()
        self.setup_kpis()
        self.setup_analytics()

    def setup_background(self):
        if self.logo_path and os.path.exists(self.logo_path):
            try:
                bg_img = Image.open(self.logo_path).convert("RGBA")
                alpha = bg_img.split()[3]
                alpha = ImageEnhance.Brightness(alpha).enhance(0.30)
                bg_img.putalpha(alpha)

                ctk_bg = ctk.CTkImage(light_image=bg_img, dark_image=bg_img, size=(450, 450))
                self.bg_label = ctk.CTkLabel(self, image=ctk_bg, text="")
                self.bg_label.place(relx=0.5, rely=0.5, anchor="center")
            except Exception as e:
                print("Error setting wallpaper:", e)

    def setup_kpis(self):
        self.rev_card = self.create_card(0, "💵 Total Revenue", "₹0.00", "#10b981")
        self.orders_card = self.create_card(1, "🛒 Total Orders", "0", "#3b82f6")
        self.cash_upi_card = self.create_card(2, "💳 Payments", "💵 0 | 📱 0 | ⏳ 0", "#16a34a")
        self.tiffin_card = self.create_card(3, "🍱 Active Tiffins", "0", "#8b5cf6")

    def create_card(self, col, title, value, accent_color):
        card = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
        card.grid(row=0, column=col, padx=6, pady=(0, 15), sticky="ew")

        lbl_title = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=12, weight="bold"), text_color="#64748b")
        lbl_title.pack(anchor="w", padx=14, pady=(14, 4))

        lbl_val = ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=20, weight="bold"), text_color=accent_color)
        lbl_val.pack(anchor="w", padx=14, pady=(0, 14))
        return lbl_val

    def setup_analytics(self):
        self.chart_frame = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=16, border_width=1, border_color="#e2e8f0")
        self.chart_frame.grid(row=1, column=0, columnspan=4, sticky="nsew", padx=6)

        current_month_name = datetime.now().strftime("%B %Y")
        header_lbl = ctk.CTkLabel(self.chart_frame, text=f"📊 Analytics & Performance - {current_month_name}", font=ctk.CTkFont(size=16, weight="bold"), text_color="#1e293b")
        header_lbl.pack(anchor="w", padx=20, pady=(15, 5))

        self.analytics_container = ctk.CTkFrame(self.chart_frame, fg_color="transparent")
        self.analytics_container.pack(fill="both", expand=True, padx=15, pady=10)

    def load_data(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Revenue & Order Totals
        cursor.execute("SELECT SUM(total), COUNT(*) FROM orders")
        row = cursor.fetchone()
        rev = row[0] if row[0] else 0.0
        orders_cnt = row[1] if row[1] else 0

        # Cash vs UPI Breakdown
        cursor.execute("SELECT payment_method, COUNT(*) FROM orders GROUP BY payment_method")
        pay_rows = cursor.fetchall()
        pay_summary = {"Cash": 0, "UPI": 0, "Pending": 0}
        for pr in pay_rows:
            if pr[0] in pay_summary:
                pay_summary[pr[0]] = pr[1]

        # Active Tiffins
        cursor.execute("SELECT COUNT(*) FROM tiffin_subscriptions WHERE status='Active'")
        tiffin_cnt = cursor.fetchone()[0]

        self.rev_card.configure(text=f"₹{rev:,.2f}")
        self.orders_card.configure(text=str(orders_cnt))
        self.cash_upi_card.configure(text=f"💵 {pay_summary['Cash']} | 📱 {pay_summary['UPI']} | ⏳ {pay_summary['Pending']}")
        self.tiffin_card.configure(text=str(tiffin_cnt))

        # Chart Render
        for w in self.analytics_container.winfo_children():
            w.destroy()

        cursor.execute("""
            SELECT i.name, SUM(oi.quantity) as qty 
            FROM order_items oi 
            JOIN items i ON oi.item_id = i.id 
            GROUP BY i.id 
            ORDER BY qty DESC 
            LIMIT 5
        """)
        items_data = cursor.fetchall()
        conn.close()

        fig, ax = plt.subplots(figsize=(8, 3.5), dpi=100)
        fig.patch.set_facecolor('#ffffff')
        ax.set_facecolor('#ffffff')

        if items_data:
            names = [item[0] for item in items_data]
            qtys = [item[1] for item in items_data]
            ax.barh(names, qtys, color='#1b4332', height=0.55)
            ax.invert_yaxis()
            ax.set_title("Best-Selling Items", fontsize=12, fontweight='bold', color='#1e293b')
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['left'].set_color('#e2e8f0')
            ax.spines['bottom'].set_color('#e2e8f0')
            ax.tick_params(colors='#64748b', labelsize=10)
        else:
            ax.text(0.5, 0.5, "No orders logged yet.", horizontalalignment='center', verticalalignment='center', fontsize=12, color='#94a3b8')
            ax.axis('off')

        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.analytics_container)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)