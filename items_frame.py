# import customtkinter as ctk
# from tkinter import filedialog, messagebox
# import sqlite3
# import os
# import shutil
# from PIL import Image
# import database

# class ItemsFrame(ctk.CTkFrame):
#     def __init__(self, parent, db_path=database.DB_PATH, assets_dir=database.ASSETS_DIR):
#         super().__init__(parent, fg_color="transparent")
#         self.db_path = db_path
#         self.assets_dir = assets_dir
#         self.selected_image_path = None
#         self.editing_item_id = None

#         self.grid_columnconfigure(0, weight=2, minsize=350)
#         self.grid_columnconfigure(1, weight=3, minsize=450)
#         self.grid_rowconfigure(0, weight=1)

#         # Form Glass Card Container
#         self.form_frame = ctk.CTkFrame(
#             self, 
#             corner_radius=20, 
#             fg_color="#14161d", 
#             border_width=1, 
#             border_color="#272a37"
#         )
#         self.form_frame.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="nsew")
#         self.setup_form()

#         # List Container
#         self.list_frame = ctk.CTkFrame(
#             self, 
#             corner_radius=20, 
#             fg_color="#14161d", 
#             border_width=1, 
#             border_color="#272a37"
#         )
#         self.list_frame.grid(row=0, column=1, padx=0, pady=0, sticky="nsew")
#         self.setup_list()

#     def setup_form(self):
#         self.form_title = ctk.CTkLabel(self.form_frame, text="Add New Item", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff")
#         self.form_title.pack(pady=(20, 15), padx=20, anchor="w")

#         ctk.CTkLabel(self.form_frame, text="Item Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
#         self.name_entry = ctk.CTkEntry(self.form_frame, placeholder_text="e.g., Butter Paneer", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
#         self.name_entry.pack(fill="x", padx=20, pady=(0, 10))

#         ctk.CTkLabel(self.form_frame, text="Category", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
#         categories = ["Indian Bread", "Main Course", "Paratha", "Starter", "Dessert", "Beverage"]
#         self.category_combo = ctk.CTkComboBox(self.form_frame, values=categories, height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f", dropdown_fg_color="#1c1f2b")
#         self.category_combo.pack(fill="x", padx=20, pady=(0, 10))

#         ctk.CTkLabel(self.form_frame, text="Item Image", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f").pack(anchor="w", padx=20, pady=(4, 2))
#         self.img_btn = ctk.CTkButton(self.form_frame, text="Choose Image", command=self.choose_image, height=36, corner_radius=10, fg_color="#1c1f2b", hover_color="#282d3f", border_width=1, border_color="#2a2e3f")
#         self.img_btn.pack(fill="x", padx=20, pady=(0, 6))

#         self.img_preview_label = ctk.CTkLabel(self.form_frame, text="No image selected", text_color="#6c728f")
#         self.img_preview_label.pack(padx=20, pady=(0, 10))

#         self.has_half_var = ctk.BooleanVar(value=False)
#         self.half_toggle = ctk.CTkCheckBox(self.form_frame, text="Enable Half / Full pricing", variable=self.has_half_var, command=self.toggle_price_fields, text_color="#a0a5c0")
#         self.half_toggle.pack(anchor="w", padx=20, pady=8)

#         self.price_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
#         self.price_frame.pack(fill="x", padx=20, pady=5)
#         self.price_frame.grid_columnconfigure(0, weight=1)
#         self.price_frame.grid_columnconfigure(1, weight=1)

#         self.full_price_label = ctk.CTkLabel(self.price_frame, text="Price", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f")
#         self.full_price_label.grid(row=0, column=0, padx=(0, 5), sticky="w")
#         self.full_price_entry = ctk.CTkEntry(self.price_frame, placeholder_text="0.00", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
#         self.full_price_entry.grid(row=1, column=0, padx=(0, 5), pady=(0, 10), sticky="ew")

#         self.half_price_label = ctk.CTkLabel(self.price_frame, text="Half Price", font=ctk.CTkFont(size=11, weight="bold"), text_color="#6c728f")
#         self.half_price_entry = ctk.CTkEntry(self.price_frame, placeholder_text="0.00", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")

#         self.btn_save = ctk.CTkButton(self.form_frame, text="Save Item", command=self.save_item, height=42, corner_radius=12, fg_color="#2563eb", hover_color="#1d4ed8", font=ctk.CTkFont(weight="bold"))
#         self.btn_save.pack(fill="x", padx=20, pady=(15, 8))

#         self.btn_cancel = ctk.CTkButton(self.form_frame, text="Cancel / Clear", command=self.clear_form, height=36, corner_radius=10, fg_color="transparent", text_color="#6c728f", hover_color="#1c1f2b")
#         self.btn_cancel.pack(fill="x", padx=20, pady=(0, 10))

#     def setup_list(self):
#         header = ctk.CTkLabel(self.list_frame, text="Available Items", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff")
#         header.pack(pady=(20, 15), padx=20, anchor="w")

#         search_container = ctk.CTkFrame(self.list_frame, fg_color="transparent")
#         search_container.pack(fill="x", padx=20, pady=(0, 10))
        
#         self.search_entry = ctk.CTkEntry(search_container, placeholder_text="Search items...", height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f")
#         self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
#         self.search_entry.bind("<KeyRelease>", lambda e: self.load_items())

#         self.category_filter = ctk.CTkComboBox(search_container, values=["All Categories", "Indian Bread", "Main Course", "Paratha", "Starter", "Dessert", "Beverage"], height=38, corner_radius=10, fg_color="#1c1f2b", border_color="#2a2e3f", command=lambda v: self.load_items())
#         self.category_filter.pack(side="right")

#         self.scroll_frame = ctk.CTkScrollableFrame(self.list_frame, fg_color="transparent")
#         self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

#         self.load_items()

#     def toggle_price_fields(self):
#         if self.has_half_var.get():
#             self.full_price_label.configure(text="Full Price")
#             self.half_price_label.grid(row=0, column=1, padx=(5, 0), sticky="w")
#             self.half_price_entry.grid(row=1, column=1, padx=(5, 0), pady=(0, 10), sticky="ew")
#         else:
#             self.full_price_label.configure(text="Price")
#             self.half_price_label.grid_forget()
#             self.half_price_entry.grid_forget()
#             self.half_price_entry.delete(0, 'end')

#     def choose_image(self):
#         file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png *.webp *.gif")])
#         if file_path:
#             self.selected_image_path = file_path
#             filename = os.path.basename(file_path)
#             self.img_preview_label.configure(text=f"Selected: {filename[:20]}...")
#             try:
#                 img = Image.open(file_path)
#                 img.thumbnail((70, 70))
#                 ctk_img = ctk.CTkImage(light_image=img, size=(70, 70))
#                 self.img_preview_label.configure(image=ctk_img, text="")
#                 self.img_preview_label._image = ctk_img
#             except Exception as e:
#                 print("Error loading preview:", e)

#     def save_item(self):
#         name = self.name_entry.get().strip()
#         category = self.category_combo.get()
#         has_half = 1 if self.has_half_var.get() else 0
#         full_price_str = self.full_price_entry.get().strip()
#         half_price_str = self.half_price_entry.get().strip()

#         if not name:
#             messagebox.showerror("Error", "Please enter item name.")
#             return

#         try:
#             price_full = float(full_price_str)
#         except ValueError:
#             messagebox.showerror("Error", "Please enter a valid Full Price.")
#             return

#         price_half = None
#         if has_half:
#             try:
#                 price_half = float(half_price_str)
#             except ValueError:
#                 messagebox.showerror("Error", "Please enter a valid Half Price.")
#                 return

#         saved_img_path = None
#         if self.selected_image_path:
#             ext = os.path.splitext(self.selected_image_path)[1]
#             sanitized_name = "".join(x for x in name if x.isalnum()).lower()
#             new_filename = f"{sanitized_name}{ext}"
#             dest_path = os.path.join(self.assets_dir, new_filename)
#             try:
#                 shutil.copy(self.selected_image_path, dest_path)
#                 saved_img_path = os.path.join("assets", new_filename)
#             except Exception as e:
#                 saved_img_path = self.selected_image_path

#         conn = sqlite3.connect(self.db_path)
#         cursor = conn.cursor()

#         try:
#             if self.editing_item_id is not None:
#                 if not saved_img_path:
#                     cursor.execute("SELECT image_path FROM items WHERE id = ?", (self.editing_item_id,))
#                     saved_img_path = cursor.fetchone()[0]

#                 cursor.execute("""
#                 UPDATE items 
#                 SET name = ?, category = ?, image_path = ?, price_full = ?, price_half = ?, has_half_price = ?
#                 WHERE id = ?
#                 """, (name, category, saved_img_path, price_full, price_half, has_half, self.editing_item_id))
#             else:
#                 cursor.execute("""
#                 INSERT INTO items (name, category, image_path, price_full, price_half, has_half_price)
#                 VALUES (?, ?, ?, ?, ?, ?)
#                 """, (name, category, saved_img_path, price_full, price_half, has_half))

#             conn.commit()
#             self.clear_form()
#             self.load_items()
#         except sqlite3.IntegrityError:
#             messagebox.showerror("Error", "An item with this name already exists.")
#         finally:
#             conn.close()

#     def clear_form(self):
#         self.editing_item_id = None
#         self.name_entry.delete(0, 'end')
#         self.full_price_entry.delete(0, 'end')
#         self.half_price_entry.delete(0, 'end')
#         self.has_half_var.set(False)
#         self.toggle_price_fields()
#         self.selected_image_path = None
#         self.img_preview_label.configure(text="No image selected", image="")
#         self.form_title.configure(text="Add New Item")
#         self.btn_save.configure(text="Save Item", fg_color="#2563eb", hover_color="#1d4ed8")

#     def edit_item(self, item):
#         self.editing_item_id = item['id']
#         self.form_title.configure(text="Edit Item")
#         self.btn_save.configure(text="Update Item", fg_color="#d97706", hover_color="#b45309")

#         self.name_entry.delete(0, 'end')
#         self.name_entry.insert(0, item['name'])
#         self.category_combo.set(item['category'])

#         self.has_half_var.set(bool(item['has_half_price']))
#         self.toggle_price_fields()

#         self.full_price_entry.delete(0, 'end')
#         self.full_price_entry.insert(0, str(item['price_full']))

#         if item['price_half'] is not None:
#             self.half_price_entry.delete(0, 'end')
#             self.half_price_entry.insert(0, str(item['price_half']))

#     def delete_item(self, item_id):
#         if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?"):
#             conn = sqlite3.connect(self.db_path)
#             cursor = conn.cursor()
#             cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
#             conn.commit()
#             conn.close()
#             self.load_items()

#     def load_items(self):
#         for widget in self.scroll_frame.winfo_children():
#             widget.destroy()

#         search_query = self.search_entry.get().strip()
#         cat_filter = self.category_filter.get()

#         conn = sqlite3.connect(self.db_path)
#         conn.row_factory = sqlite3.Row
#         cursor = conn.cursor()

#         sql = "SELECT * FROM items WHERE 1=1"
#         params = []

#         if search_query:
#             sql += " AND name LIKE ?"
#             params.append(f"%{search_query}%")
        
#         if cat_filter and cat_filter != "All Categories":
#             sql += " AND category = ?"
#             params.append(cat_filter)

#         sql += " ORDER BY category, name"
#         cursor.execute(sql, params)
#         rows = cursor.fetchall()
#         conn.close()

#         for idx, row in enumerate(rows):
#             item = dict(row)
            
#             card = ctk.CTkFrame(
#                 self.scroll_frame, 
#                 height=90, 
#                 corner_radius=14, 
#                 fg_color="#1c1f2b", 
#                 border_width=1, 
#                 border_color="#272a37"
#             )
#             card.pack(fill="x", pady=4, padx=2)
#             card.pack_propagate(False)

#             img_label = ctk.CTkLabel(card, text="", width=70, height=70, fg_color="#14161d", corner_radius=10)
#             img_label.pack(side="left", padx=10, pady=10)

#             if item['image_path']:
#                 abs_path = os.path.join(os.path.dirname(self.db_path), item['image_path'])
#                 if os.path.exists(abs_path):
#                     try:
#                         img = Image.open(abs_path)
#                         img.thumbnail((70, 70))
#                         ctk_img = ctk.CTkImage(light_image=img, size=(70, 70))
#                         img_label.configure(image=ctk_img)
#                         img_label._image = ctk_img
#                     except Exception as e:
#                         pass

#             info_frame = ctk.CTkFrame(card, fg_color="transparent")
#             info_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

#             name_lbl = ctk.CTkLabel(info_frame, text=item['name'], font=ctk.CTkFont(size=14, weight="bold"), anchor="w", text_color="#ffffff")
#             name_lbl.pack(fill="x", anchor="w")

#             cat_lbl = ctk.CTkLabel(info_frame, text=item['category'], font=ctk.CTkFont(size=11), text_color="#6c728f", anchor="w")
#             cat_lbl.pack(fill="x", anchor="w")

#             price_text = f"Full: ₹{item['price_full']:.2f} | Half: ₹{item['price_half']:.2f}" if item['has_half_price'] else f"Price: ₹{item['price_full']:.2f}"
#             price_lbl = ctk.CTkLabel(info_frame, text=price_text, font=ctk.CTkFont(size=12, weight="bold"), text_color="#4ade80", anchor="w")
#             price_lbl.pack(fill="x", anchor="w")

#             actions_frame = ctk.CTkFrame(card, fg_color="transparent")
#             actions_frame.pack(side="right", padx=10)

#             edit_btn = ctk.CTkButton(actions_frame, text="Edit", width=60, height=30, corner_radius=8, fg_color="#2563eb", hover_color="#1d4ed8", command=lambda it=item: self.edit_item(it))
#             edit_btn.pack(side="left", padx=3)

#             delete_btn = ctk.CTkButton(actions_frame, text="Delete", width=60, height=30, corner_radius=8, fg_color="#33181c", text_color="#ef4444", hover_color="#451a20", command=lambda i_id=item['id']: self.delete_item(i_id))
#             delete_btn.pack(side="left", padx=3)


import customtkinter as ctk
from tkinter import filedialog, messagebox
import sqlite3
import os
import shutil
from PIL import Image, ImageEnhance
import database

class ItemsFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH, assets_dir=database.ASSETS_DIR, logo_path=None):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path
        self.assets_dir = assets_dir
        self.logo_path = logo_path
        self.selected_image_path = None
        self.editing_item_id = None

        self.grid_columnconfigure(0, weight=2, minsize=350)
        self.grid_columnconfigure(1, weight=3, minsize=450)
        self.grid_rowconfigure(0, weight=1)

        self.setup_background()

        # Form Card Container (Matching Light Theme)
        self.form_frame = ctk.CTkFrame(
            self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0"
        )
        self.form_frame.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="nsew")
        self.setup_form()

        # List Container
        self.list_frame = ctk.CTkFrame(
            self, corner_radius=16, fg_color="#ffffff", border_width=1, border_color="#e2e8f0"
        )
        self.list_frame.grid(row=0, column=1, padx=0, pady=0, sticky="nsew")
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
                print("Error setting wallpaper:", e)

    def setup_form(self):
        self.form_title = ctk.CTkLabel(self.form_frame, text="Add New Item", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b")
        self.form_title.pack(pady=(20, 15), padx=20, anchor="w")

        ctk.CTkLabel(self.form_frame, text="Item Name", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
        self.name_entry = ctk.CTkEntry(self.form_frame, placeholder_text="e.g., Butter Paneer", height=38, corner_radius=10, fg_color="#f8fafc", border_color="#cbd5e1")
        self.name_entry.pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(self.form_frame, text="Category", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
        categories = ["Parathas", "Indian Bread", "Rice", "Main Course", "Snacks", "Combo", "Veg Thali", "Custom"]
        self.category_combo = ctk.CTkComboBox(self.form_frame, values=categories, height=38, corner_radius=10, fg_color="#f8fafc", border_color="#cbd5e1")
        self.category_combo.pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(self.form_frame, text="Item Image", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b").pack(anchor="w", padx=20, pady=(4, 2))
        self.img_btn = ctk.CTkButton(self.form_frame, text="Choose Image", command=self.choose_image, height=36, corner_radius=10, fg_color="#f8fafc", text_color="#1e293b", hover_color="#e2e8f0", border_width=1, border_color="#cbd5e1")
        self.img_btn.pack(fill="x", padx=20, pady=(0, 6))

        self.img_preview_label = ctk.CTkLabel(self.form_frame, text="No image selected", text_color="#64748b")
        self.img_preview_label.pack(padx=20, pady=(0, 10))

        self.has_half_var = ctk.BooleanVar(value=False)
        self.half_toggle = ctk.CTkCheckBox(self.form_frame, text="Enable Half / Full pricing", variable=self.has_half_var, command=self.toggle_price_fields, text_color="#1e293b")
        self.half_toggle.pack(anchor="w", padx=20, pady=8)

        self.price_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        self.price_frame.pack(fill="x", padx=20, pady=5)
        self.price_frame.grid_columnconfigure((0, 1), weight=1)

        self.full_price_label = ctk.CTkLabel(self.price_frame, text="Price", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b")
        self.full_price_label.grid(row=0, column=0, padx=(0, 5), sticky="w")
        self.full_price_entry = ctk.CTkEntry(self.price_frame, placeholder_text="0.00", height=38, corner_radius=10, fg_color="#f8fafc", border_color="#cbd5e1")
        self.full_price_entry.grid(row=1, column=0, padx=(0, 5), pady=(0, 10), sticky="ew")

        self.half_price_label = ctk.CTkLabel(self.price_frame, text="Half Price", font=ctk.CTkFont(size=11, weight="bold"), text_color="#64748b")
        self.half_price_entry = ctk.CTkEntry(self.price_frame, placeholder_text="0.00", height=38, corner_radius=10, fg_color="#f8fafc", border_color="#cbd5e1")

        self.btn_save = ctk.CTkButton(self.form_frame, text="Save Item", command=self.save_item, height=42, corner_radius=12, fg_color="#1b4332", hover_color="#2d6a4f", font=ctk.CTkFont(weight="bold"))
        self.btn_save.pack(fill="x", padx=20, pady=(15, 8))

        self.btn_cancel = ctk.CTkButton(self.form_frame, text="Cancel / Clear", command=self.clear_form, height=36, corner_radius=10, fg_color="transparent", text_color="#64748b", hover_color="#f1f5f9")
        self.btn_cancel.pack(fill="x", padx=20, pady=(0, 10))

    def setup_list(self):
        header = ctk.CTkLabel(self.list_frame, text="Available Items", font=ctk.CTkFont(size=18, weight="bold"), text_color="#1e293b")
        header.pack(pady=(20, 15), padx=20, anchor="w")

        search_container = ctk.CTkFrame(self.list_frame, fg_color="transparent")
        search_container.pack(fill="x", padx=20, pady=(0, 10))

        self.search_entry = ctk.CTkEntry(search_container, placeholder_text="Search items...", height=38, corner_radius=10, fg_color="#f8fafc", border_color="#cbd5e1")
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.search_entry.bind("<KeyRelease>", lambda e: self.load_items())

        self.category_filter = ctk.CTkComboBox(search_container, values=["All Categories", "Parathas", "Indian Bread", "Rice", "Main Course", "Snacks", "Combo", "Veg Thali", "Custom"], height=38, corner_radius=10, fg_color="#f8fafc", border_color="#cbd5e1", command=lambda v: self.load_items())
        self.category_filter.pack(side="right")

        self.scroll_frame = ctk.CTkScrollableFrame(self.list_frame, fg_color="transparent")
        self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_items()

    def toggle_price_fields(self):
        if self.has_half_var.get():
            self.full_price_label.configure(text="Full Price")
            self.half_price_label.grid(row=0, column=1, padx=(5, 0), sticky="w")
            self.half_price_entry.grid(row=1, column=1, padx=(5, 0), pady=(0, 10), sticky="ew")
        else:
            self.full_price_label.configure(text="Price")
            self.half_price_label.grid_forget()
            self.half_price_entry.grid_forget()
            self.half_price_entry.delete(0, 'end')

    def choose_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.jpeg *.png *.webp *.gif")])
        if file_path:
            self.selected_image_path = file_path
            filename = os.path.basename(file_path)
            self.img_preview_label.configure(text=f"Selected: {filename[:20]}...")
            try:
                img = Image.open(file_path)
                img.thumbnail((70, 70))
                ctk_img = ctk.CTkImage(light_image=img, size=(70, 70))
                self.img_preview_label.configure(image=ctk_img, text="")
                self.img_preview_label._image = ctk_img
            except Exception as e:
                print("Error loading preview:", e)

    def save_item(self):
        name = self.name_entry.get().strip()
        category = self.category_combo.get()
        has_half = 1 if self.has_half_var.get() else 0
        full_price_str = self.full_price_entry.get().strip()
        half_price_str = self.half_price_entry.get().strip()

        if not name:
            messagebox.showerror("Error", "Please enter item name.")
            return

        try:
            price_full = float(full_price_str)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid Full Price.")
            return

        price_half = None
        if has_half:
            try:
                price_half = float(half_price_str)
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid Half Price.")
                return

        saved_img_path = None
        if self.selected_image_path:
            ext = os.path.splitext(self.selected_image_path)[1]
            sanitized_name = "".join(x for x in name if x.isalnum()).lower()
            new_filename = f"{sanitized_name}{ext}"
            dest_path = os.path.join(self.assets_dir, new_filename)
            try:
                shutil.copy(self.selected_image_path, dest_path)
                saved_img_path = os.path.join("assets", new_filename)
            except Exception:
                saved_img_path = self.selected_image_path

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            if self.editing_item_id is not None:
                if not saved_img_path:
                    cursor.execute("SELECT image_path FROM items WHERE id = ?", (self.editing_item_id,))
                    saved_img_path = cursor.fetchone()[0]

                cursor.execute("""
                UPDATE items
                SET name = ?, category = ?, image_path = ?, price_full = ?, price_half = ?, has_half_price = ?
                WHERE id = ?
                """, (name, category, saved_img_path, price_full, price_half, has_half, self.editing_item_id))

                database.record_change(cursor, 'items', self.editing_item_id, 'UPDATE', database.row_as_dict(cursor, 'items', self.editing_item_id))
            else:
                item_id = database.new_id()
                cursor.execute("""
                INSERT INTO items (id, name, category, image_path, price_full, price_half, has_half_price)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (item_id, name, category, saved_img_path, price_full, price_half, has_half))

                database.record_change(cursor, 'items', item_id, 'INSERT', database.row_as_dict(cursor, 'items', item_id))

            conn.commit()
            self.clear_form()
            self.load_items()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "An item with this name already exists.")
        finally:
            conn.close()

    def clear_form(self):
        self.editing_item_id = None
        self.name_entry.delete(0, 'end')
        self.full_price_entry.delete(0, 'end')
        self.half_price_entry.delete(0, 'end')
        self.has_half_var.set(False)
        self.toggle_price_fields()
        self.selected_image_path = None
        self.img_preview_label.configure(text="No image selected", image="")
        self.form_title.configure(text="Add New Item")
        self.btn_save.configure(text="Save Item", fg_color="#1b4332", hover_color="#2d6a4f")

    def edit_item(self, item):
        self.editing_item_id = item['id']
        self.form_title.configure(text="Edit Item")
        self.btn_save.configure(text="Update Item", fg_color="#d97706", hover_color="#b45309")

        self.name_entry.delete(0, 'end')
        self.name_entry.insert(0, item['name'])
        self.category_combo.set(item['category'])

        self.has_half_var.set(bool(item['has_half_price']))
        self.toggle_price_fields()

        self.full_price_entry.delete(0, 'end')
        self.full_price_entry.insert(0, str(item['price_full']))

        if item['price_half'] is not None:
            self.half_price_entry.delete(0, 'end')
            self.half_price_entry.insert(0, str(item['price_half']))

    def delete_item(self, item_id):
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?"):
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            now = database.now_iso()
            cursor.execute("UPDATE items SET deleted_at = ?, updated_at = ? WHERE id = ?", (now, now, item_id))
            database.record_change(cursor, 'items', item_id, 'DELETE', database.row_as_dict(cursor, 'items', item_id))
            conn.commit()
            conn.close()
            self.load_items()

    def load_items(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        search_query = self.search_entry.get().strip()
        cat_filter = self.category_filter.get()

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        sql = "SELECT * FROM items WHERE deleted_at IS NULL"
        params = []

        if search_query:
            sql += " AND name LIKE ?"
            params.append(f"%{search_query}%")

        if cat_filter and cat_filter != "All Categories":
            sql += " AND category = ?"
            params.append(cat_filter)

        sql += " ORDER BY category, name"
        cursor.execute(sql, params)
        rows = cursor.fetchall()
        conn.close()

        for idx, row in enumerate(rows):
            item = dict(row)

            card = ctk.CTkFrame(
                self.scroll_frame, 
                height=90, 
                corner_radius=14, 
                fg_color="#f8fafc", 
                border_width=1, 
                border_color="#e2e8f0"
            )
            card.pack(fill="x", pady=4, padx=2)
            card.pack_propagate(False)

            img_label = ctk.CTkLabel(card, text="", width=70, height=70, fg_color="#e2e8f0", corner_radius=10)
            img_label.pack(side="left", padx=10, pady=10)

            if item['image_path']:
                abs_path = os.path.join(os.path.dirname(self.db_path), item['image_path'])
                if os.path.exists(abs_path):
                    try:
                        img = Image.open(abs_path)
                        img.thumbnail((70, 70))
                        ctk_img = ctk.CTkImage(light_image=img, size=(70, 70))
                        img_label.configure(image=ctk_img)
                        img_label._image = ctk_img
                    except Exception:
                        pass

            info_frame = ctk.CTkFrame(card, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

            name_lbl = ctk.CTkLabel(info_frame, text=item['name'], font=ctk.CTkFont(size=14, weight="bold"), anchor="w", text_color="#1e293b")
            name_lbl.pack(fill="x", anchor="w")

            cat_lbl = ctk.CTkLabel(info_frame, text=item['category'], font=ctk.CTkFont(size=11), text_color="#64748b", anchor="w")
            cat_lbl.pack(fill="x", anchor="w")

            price_text = f"Full: ₹{item['price_full']:.2f} | Half: ₹{item['price_half']:.2f}" if item['has_half_price'] else f"Price: ₹{item['price_full']:.2f}"
            price_lbl = ctk.CTkLabel(info_frame, text=price_text, font=ctk.CTkFont(size=12, weight="bold"), text_color="#16a34a", anchor="w")
            price_lbl.pack(fill="x", anchor="w")

            actions_frame = ctk.CTkFrame(card, fg_color="transparent")
            actions_frame.pack(side="right", padx=10)

            edit_btn = ctk.CTkButton(actions_frame, text="Edit", width=60, height=30, corner_radius=8, fg_color="#1b4332", hover_color="#2d6a4f", command=lambda it=item: self.edit_item(it))
            edit_btn.pack(side="left", padx=3)

            delete_btn = ctk.CTkButton(actions_frame, text="Delete", width=60, height=30, corner_radius=8, fg_color="#fee2e2", text_color="#dc2626", hover_color="#fca5a5", command=lambda i_id=item['id']: self.delete_item(i_id))
            delete_btn.pack(side="left", padx=3)