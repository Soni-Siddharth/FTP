import customtkinter as ctk
from tkinter import filedialog, messagebox
import sqlite3
import os
import shutil
from PIL import Image
import database

class ItemsFrame(ctk.CTkFrame):
    def __init__(self, parent, db_path=database.DB_PATH, assets_dir=database.ASSETS_DIR):
        super().__init__(parent, fg_color="transparent")
        self.db_path = db_path
        self.assets_dir = assets_dir
        self.selected_image_path = None
        self.editing_item_id = None

        # Grid config
        self.grid_columnconfigure(0, weight=2, minsize=350)
        self.grid_columnconfigure(1, weight=3, minsize=450)
        self.grid_rowconfigure(0, weight=1)

        # Left Column: Add/Edit Item Form
        self.form_frame = ctk.CTkFrame(self, corner_radius=15)
        self.form_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.setup_form()

        # Right Column: Items List
        self.list_frame = ctk.CTkFrame(self, corner_radius=15)
        self.list_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.setup_list()

    def setup_form(self):
        # Form Title
        self.form_title = ctk.CTkLabel(self.form_frame, text="Add New Item", font=ctk.CTkFont(size=20, weight="bold"))
        self.form_title.pack(pady=20, padx=20, anchor="w")

        # Name Entry
        ctk.CTkLabel(self.form_frame, text="Item Name:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.name_entry = ctk.CTkEntry(self.form_frame, placeholder_text="e.g., Butter Paneer", height=35)
        self.name_entry.pack(fill="x", padx=20, pady=(0, 10))

        # Category Combobox
        ctk.CTkLabel(self.form_frame, text="Category:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        categories = ["Indian Bread", "Main Course", "Paratha", "Starter", "Dessert", "Beverage"]
        self.category_combo = ctk.CTkComboBox(self.form_frame, values=categories, height=35)
        self.category_combo.pack(fill="x", padx=20, pady=(0, 10))

        # Image Picker & Preview Frame
        ctk.CTkLabel(self.form_frame, text="Item Image:", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=20, pady=(5, 2))
        self.img_btn = ctk.CTkButton(self.form_frame, text="Choose Image", command=self.choose_image, height=35, fg_color="#2b2b2b", hover_color="#3b3b3b")
        self.img_btn.pack(fill="x", padx=20, pady=(0, 10))

        self.img_preview_label = ctk.CTkLabel(self.form_frame, text="No image selected", text_color="gray")
        self.img_preview_label.pack(padx=20, pady=(0, 10))

        # Half/Full Price Toggle
        self.has_half_var = ctk.BooleanVar(value=False)
        self.half_toggle = ctk.CTkCheckBox(self.form_frame, text="Has Half/Full plate pricing?", variable=self.has_half_var, command=self.toggle_price_fields)
        self.half_toggle.pack(anchor="w", padx=20, pady=10)

        # Price Fields Container
        self.price_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        self.price_frame.pack(fill="x", padx=20, pady=5)
        self.price_frame.grid_columnconfigure(0, weight=1)
        self.price_frame.grid_columnconfigure(1, weight=1)

        # Full Price
        self.full_price_label = ctk.CTkLabel(self.price_frame, text="Price:", font=ctk.CTkFont(weight="bold"))
        self.full_price_label.grid(row=0, column=0, padx=(0, 5), pady=2, sticky="w")
        self.full_price_entry = ctk.CTkEntry(self.price_frame, placeholder_text="0.00", height=35)
        self.full_price_entry.grid(row=1, column=0, padx=(0, 5), pady=(0, 10), sticky="ew")

        # Half Price
        self.half_price_label = ctk.CTkLabel(self.price_frame, text="Half Price:", font=ctk.CTkFont(weight="bold"))
        self.half_price_entry = ctk.CTkEntry(self.price_frame, placeholder_text="0.00", height=35)

        # Action Buttons
        self.btn_save = ctk.CTkButton(self.form_frame, text="Save Item", command=self.save_item, height=40, fg_color="#2eb85c", hover_color="#229949")
        self.btn_save.pack(fill="x", padx=20, pady=(20, 10))

        self.btn_cancel = ctk.CTkButton(self.form_frame, text="Cancel / Clear", command=self.clear_form, height=40, fg_color="#e55353", hover_color="#d93737")
        # Keep cancel hidden unless editing
        self.btn_cancel.pack(fill="x", padx=20, pady=(0, 10))

    def setup_list(self):
        # Header
        header = ctk.CTkLabel(self.list_frame, text="Available Food Items", font=ctk.CTkFont(size=20, weight="bold"))
        header.pack(pady=20, padx=20, anchor="w")

        # Search Bar
        search_container = ctk.CTkFrame(self.list_frame, fg_color="transparent")
        search_container.pack(fill="x", padx=20, pady=(0, 10))
        
        self.search_entry = ctk.CTkEntry(search_container, placeholder_text="Search items by name...", height=35)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.search_entry.bind("<KeyRelease>", lambda e: self.load_items())

        self.category_filter = ctk.CTkComboBox(search_container, values=["All Categories", "Indian Bread", "Main Course", "Paratha", "Starter", "Dessert", "Beverage"], height=35, command=lambda v: self.load_items())
        self.category_filter.pack(side="right", padx=(0, 0))

        # Items List Scrollable Area
        self.scroll_frame = ctk.CTkScrollableFrame(self.list_frame, fg_color="transparent")
        self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_items()

    def toggle_price_fields(self):
        if self.has_half_var.get():
            self.full_price_label.configure(text="Full Price:")
            self.half_price_label.grid(row=0, column=1, padx=(5, 0), pady=2, sticky="w")
            self.half_price_entry.grid(row=1, column=1, padx=(5, 0), pady=(0, 10), sticky="ew")
        else:
            self.full_price_label.configure(text="Price:")
            self.half_price_label.grid_forget()
            self.half_price_entry.grid_forget()
            self.half_price_entry.delete(0, 'end')

    def choose_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.webp *.gif")]
        )
        if file_path:
            self.selected_image_path = file_path
            filename = os.path.basename(file_path)
            self.img_preview_label.configure(text=f"Selected: {filename[:25]}...")
            
            # Show small preview if possible
            try:
                img = Image.open(file_path)
                img.thumbnail((80, 80))
                ctk_img = ctk.CTkImage(light_image=img, size=(80, 80))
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
            messagebox.showerror("Error", "Please enter a valid number for Price.")
            return

        price_half = None
        if has_half:
            try:
                price_half = float(half_price_str)
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid number for Half Price.")
                return

        # Save Image to assets folder
        saved_img_path = None
        if self.selected_image_path:
            # Create a unique filename
            ext = os.path.splitext(self.selected_image_path)[1]
            sanitized_name = "".join(x for x in name if x.isalnum()).lower()
            new_filename = f"{sanitized_name}{ext}"
            dest_path = os.path.join(self.assets_dir, new_filename)
            try:
                shutil.copy(self.selected_image_path, dest_path)
                saved_img_path = os.path.join("assets", new_filename)
            except Exception as e:
                print("Error copying image:", e)
                # Fallback to absolute if copy fails (not recommended, but safety measure)
                saved_img_path = self.selected_image_path

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            if self.editing_item_id is not None:
                # If editing and image not changed, keep old image
                if not saved_img_path:
                    cursor.execute("SELECT image_path FROM items WHERE id = ?", (self.editing_item_id,))
                    saved_img_path = cursor.fetchone()[0]

                cursor.execute("""
                UPDATE items 
                SET name = ?, category = ?, image_path = ?, price_full = ?, price_half = ?, has_half_price = ?
                WHERE id = ?
                """, (name, category, saved_img_path, price_full, price_half, has_half, self.editing_item_id))
                messagebox.showinfo("Success", "Item updated successfully!")
            else:
                cursor.execute("""
                INSERT INTO items (name, category, image_path, price_full, price_half, has_half_price)
                VALUES (?, ?, ?, ?, ?, ?)
                """, (name, category, saved_img_path, price_full, price_half, has_half))
                messagebox.showinfo("Success", "Item added successfully!")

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
        if hasattr(self.img_preview_label, "_image"):
            del self.img_preview_label._image
        self.form_title.configure(text="Add New Item")
        self.btn_save.configure(text="Save Item", fg_color="#2eb85c", hover_color="#229949")

    def edit_item(self, item):
        self.editing_item_id = item['id']
        self.form_title.configure(text="Edit Item")
        self.btn_save.configure(text="Update Item", fg_color="#f9b115", hover_color="#d8960b")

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

        if item['image_path']:
            self.selected_image_path = None
            abs_path = os.path.join(os.path.dirname(self.db_path), item['image_path'])
            if os.path.exists(abs_path):
                try:
                    img = Image.open(abs_path)
                    img.thumbnail((80, 80))
                    ctk_img = ctk.CTkImage(light_image=img, size=(80, 80))
                    self.img_preview_label.configure(image=ctk_img, text="")
                    self.img_preview_label._image = ctk_img
                except Exception as e:
                    self.img_preview_label.configure(text="Image error", image="")
            else:
                self.img_preview_label.configure(text="Image not found", image="")
        else:
            self.img_preview_label.configure(text="No image selected", image="")

    def delete_item(self, item_id):
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?"):
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
            conn.commit()
            conn.close()
            self.load_items()
            if self.editing_item_id == item_id:
                self.clear_form()

    def load_items(self):
        # Clear current scroll list
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        search_query = self.search_entry.get().strip()
        cat_filter = self.category_filter.get()

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        sql = "SELECT * FROM items WHERE 1=1"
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
            
            # Item Container Card
            card = ctk.CTkFrame(self.scroll_frame, height=90)
            card.pack(fill="x", pady=5, padx=5)
            card.pack_propagate(False)

            # Left: Thumbnail image
            img_label = ctk.CTkLabel(card, text="", width=70, height=70, fg_color="#1d1d1d", corner_radius=8)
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
                    except Exception as e:
                        print("Card image error:", e)

            # Middle: Text Information
            info_frame = ctk.CTkFrame(card, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

            name_lbl = ctk.CTkLabel(info_frame, text=item['name'], font=ctk.CTkFont(size=15, weight="bold"), anchor="w")
            name_lbl.pack(fill="x", anchor="w")

            cat_lbl = ctk.CTkLabel(info_frame, text=item['category'], font=ctk.CTkFont(size=12, slant="italic"), text_color="gray", anchor="w")
            cat_lbl.pack(fill="x", anchor="w")

            # Price info
            if item['has_half_price']:
                price_text = f"Full: ₹{item['price_full']:.2f} | Half: ₹{item['price_half']:.2f}"
            else:
                price_text = f"Price: ₹{item['price_full']:.2f}"

            price_lbl = ctk.CTkLabel(info_frame, text=price_text, font=ctk.CTkFont(size=13, weight="bold"), text_color="#2eb85c", anchor="w")
            price_lbl.pack(fill="x", anchor="w")

            # Right: Edit / Delete buttons
            actions_frame = ctk.CTkFrame(card, fg_color="transparent")
            actions_frame.pack(side="right", padx=10)

            edit_btn = ctk.CTkButton(actions_frame, text="Edit", width=60, height=30, fg_color="#321fdb", hover_color="#2215a3", command=lambda it=item: self.edit_item(it))
            edit_btn.pack(side="left", padx=5)

            delete_btn = ctk.CTkButton(actions_frame, text="Delete", width=60, height=30, fg_color="#e55353", hover_color="#d93737", command=lambda i_id=item['id']: self.delete_item(i_id))
            delete_btn.pack(side="left", padx=5)
