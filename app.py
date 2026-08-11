# # import customtkinter as ctk
# # import database
# # from pos_frame import POSFrame
# # from items_frame import ItemsFrame  # Fixed import
# # from tiffin_frame import TiffinFrame

# # # Set modern style defaults
# # ctk.set_appearance_mode("Dark")
# # ctk.set_default_color_theme("blue")

# # class CloudKitchenApp(ctk.CTk):
# #     def __init__(self):
# #         super().__init__()

# #         # Initialize Database
# #         database.init_db()

# #         # Window Settings
# #         self.title("Cloud Kitchen Management System")
# #         self.geometry("1150x720")
# #         self.minsize(1050, 650)
# #         self.configure(fg_color="#0d0e12")  # Deep futuristic dark background

# #         # Configure Grid Layout
# #         self.grid_columnconfigure(0, weight=0, minsize=240)  # Glass Sidebar
# #         self.grid_columnconfigure(1, weight=1)               # Main Content Area
# #         self.grid_rowconfigure(0, weight=1)

# #         self.setup_sidebar()
# #         self.setup_content_area()

# #         # Select POS by default
# #         self.select_frame("POS")

# #     def setup_sidebar(self):
# #         # Sidebar Container Card with Glass Border Effect
# #         self.sidebar_frame = ctk.CTkFrame(
# #             self, 
# #             width=240, 
# #             corner_radius=20, 
# #             fg_color="#14161d", 
# #             border_width=1, 
# #             border_color="#272a37"
# #         )
# #         self.sidebar_frame.grid(row=0, column=0, padx=(15, 5), pady=15, sticky="nsew")
# #         self.sidebar_frame.grid_rowconfigure(5, weight=1)

# #         # App Brand Header
# #         self.logo_label = ctk.CTkLabel(
# #             self.sidebar_frame, 
# #             text="✨ KITCHEN OS", 
# #             font=ctk.CTkFont(family="Inter", size=22, weight="bold"),
# #             text_color="#ffffff"
# #         )
# #         self.logo_label.grid(row=0, column=0, padx=20, pady=(25, 2))

# #         self.tag_label = ctk.CTkLabel(
# #             self.sidebar_frame, 
# #             text="Smart Management Suite", 
# #             font=ctk.CTkFont(size=11, weight="bold"), 
# #             text_color="#6c728f"
# #         )
# #         self.tag_label.grid(row=1, column=0, padx=20, pady=(0, 25))

# #         # Modern Navigation Items
# #         self.btn_pos = ctk.CTkButton(
# #             self.sidebar_frame, 
# #             text=" 🛒  Place Orders (POS)", 
# #             font=ctk.CTkFont(size=13, weight="bold"),
# #             height=42,
# #             corner_radius=12,
# #             anchor="w",
# #             fg_color="transparent",
# #             text_color="#a0a5c0",
# #             hover_color="#1e2230",
# #             command=lambda: self.select_frame("POS")
# #         )
# #         self.btn_pos.grid(row=2, column=0, padx=15, pady=6, sticky="ew")

# #         self.btn_items = ctk.CTkButton(
# #             self.sidebar_frame, 
# #             text=" 🍲  Manage Food Items", 
# #             font=ctk.CTkFont(size=13, weight="bold"),
# #             height=42,
# #             corner_radius=12,
# #             anchor="w",
# #             fg_color="transparent",
# #             text_color="#a0a5c0",
# #             hover_color="#1e2230",
# #             command=lambda: self.select_frame("ITEMS")
# #         )
# #         self.btn_items.grid(row=3, column=0, padx=15, pady=6, sticky="ew")

# #         self.btn_tiffin = ctk.CTkButton(
# #             self.sidebar_frame, 
# #             text=" 🍱  Tiffin Services", 
# #             font=ctk.CTkFont(size=13, weight="bold"),
# #             height=42,
# #             corner_radius=12,
# #             anchor="w",
# #             fg_color="transparent",
# #             text_color="#a0a5c0",
# #             hover_color="#1e2230",
# #             command=lambda: self.select_frame("TIFFIN")
# #         )
# #         self.btn_tiffin.grid(row=4, column=0, padx=15, pady=6, sticky="ew")

# #         # Theme Selector Control
# #         self.theme_label = ctk.CTkLabel(
# #             self.sidebar_frame, 
# #             text="Theme Preference", 
# #             font=ctk.CTkFont(size=11, weight="bold"), 
# #             text_color="#6c728f", 
# #             anchor="w"
# #         )
# #         self.theme_label.grid(row=6, column=0, padx=20, pady=(10, 2), sticky="w")
        
# #         self.theme_option = ctk.CTkOptionMenu(
# #             self.sidebar_frame, 
# #             values=["Dark", "Light", "System"], 
# #             command=self.change_theme,
# #             fg_color="#1e2230",
# #             button_color="#282d3f",
# #             button_hover_color="#333a50",
# #             corner_radius=10,
# #             dropdown_fg_color="#1e2230"
# #         )
# #         self.theme_option.grid(row=7, column=0, padx=15, pady=(0, 20), sticky="ew")

# #     def setup_content_area(self):
# #         self.content_container = ctk.CTkFrame(self, fg_color="transparent")
# #         self.content_container.grid(row=0, column=1, sticky="nsew", padx=(5, 15), pady=15)
# #         self.content_container.grid_columnconfigure(0, weight=1)
# #         self.content_container.grid_rowconfigure(0, weight=1)

# #         self.frames = {
# #             "POS": POSFrame(self.content_container),
# #             "ITEMS": ItemsFrame(self.content_container),
# #             "TIFFIN": TiffinFrame(self.content_container)
# #         }

# #         for frame in self.frames.values():
# #             frame.grid(row=0, column=0, sticky="nsew")

# #     def select_frame(self, name):
# #         buttons = {
# #             "POS": self.btn_pos,
# #             "ITEMS": self.btn_items,
# #             "TIFFIN": self.btn_tiffin
# #         }

# #         for btn_name, btn in buttons.items():
# #             if btn_name == name:
# #                 btn.configure(fg_color="#2563eb", text_color="#ffffff")
# #             else:
# #                 btn.configure(fg_color="transparent", text_color="#a0a5c0")

# #         for frame_name, frame in self.frames.items():
# #             if frame_name == name:
# #                 frame.grid(row=0, column=0, sticky="nsew")
# #                 if hasattr(frame, "load_items"):
# #                     frame.load_items()
# #                 elif hasattr(frame, "load_subscriptions"):
# #                     frame.load_subscriptions()
# #             else:
# #                 frame.grid_forget()

# #     def change_theme(self, mode):
# #         ctk.set_appearance_mode(mode)

# # if __name__ == "__main__":
# #     app = CloudKitchenApp()
# #     app.mainloop()


# import customtkinter as ctk
# import database
# from pos_frame import POSFrame
# from items_frame import ItemsFrame
# from tiffin_frame import TiffinFrame
# from dashboard_frame import DashboardFrame

# ctk.set_appearance_mode("Light")  # Set clean white modern light theme
# ctk.set_default_color_theme("blue")

# class CloudKitchenApp(ctk.CTk):
#     def __init__(self):
#         super().__init__()

#         # Initialize DB
#         database.init_db()

#         self.title("Billit - Cloud Kitchen & Restaurant Management")
#         self.geometry("1280x800")
#         self.minsize(1100, 700)
#         self.configure(fg_color="#f8fafc")  # Clean slate light background

#         # Configure Main Grid Layout
#         self.grid_columnconfigure(0, weight=0, minsize=220)  # Left Navigation Sidebar
#         self.grid_columnconfigure(1, weight=1)               # Main Content Area
#         self.grid_rowconfigure(0, weight=1)

#         self.setup_sidebar()
#         self.setup_content_area()

#         # Default View: Dashboard
#         self.select_frame("DASHBOARD")

#     def setup_sidebar(self):
#         self.sidebar_frame = ctk.CTkFrame(
#             self, 
#             width=220, 
#             corner_radius=0, 
#             fg_color="#ffffff", 
#             border_width=1, 
#             border_color="#e2e8f0"
#         )
#         self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
#         self.sidebar_frame.grid_rowconfigure(6, weight=1)

#         # Brand Header
#         self.logo_label = ctk.CTkLabel(
#             self.sidebar_frame, 
#             text=" billit •", 
#             font=ctk.CTkFont(size=24, weight="bold"),
#             text_color="#dc2626"
#         )
#         self.logo_label.grid(row=0, column=0, padx=20, pady=(25, 25), sticky="w")

#         # Sidebar Buttons
#         self.btn_dash = self.create_nav_button("📊  Dashboard", "DASHBOARD", row=1)
#         self.btn_pos = self.create_nav_button("🛒  POS Orders", "POS", row=2)
#         self.btn_items = ctk.CTkButton(
#             self.sidebar_frame, text="🍲  Menu Items", font=ctk.CTkFont(size=14, weight="bold"),
#             height=40, corner_radius=10, anchor="w", fg_color="transparent", text_color="#64748b",
#             hover_color="#f1f5f9", command=lambda: self.select_frame("ITEMS")
#         )
#         self.btn_items.grid(row=3, column=0, padx=12, pady=4, sticky="ew")

#         self.btn_tiffin = ctk.CTkButton(
#             self.sidebar_frame, text="🍱  Tiffin Services", font=ctk.CTkFont(size=14, weight="bold"),
#             height=40, corner_radius=10, anchor="w", fg_color="transparent", text_color="#64748b",
#             hover_color="#f1f5f9", command=lambda: self.select_frame("TIFFIN")
#         )
#         self.btn_tiffin.grid(row=4, column=0, padx=12, pady=4, sticky="ew")

#     def create_nav_button(self, text, frame_key, row):
#         btn = ctk.CTkButton(
#             self.sidebar_frame, text=text, font=ctk.CTkFont(size=14, weight="bold"),
#             height=40, corner_radius=10, anchor="w", fg_color="transparent", text_color="#64748b",
#             hover_color="#f1f5f9", command=lambda: self.select_frame(frame_key)
#         )
#         btn.grid(row=row, column=0, padx=12, pady=4, sticky="ew")
#         return btn

#     def setup_content_area(self):
#         self.content_container = ctk.CTkFrame(self, fg_color="transparent")
#         self.content_container.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
#         self.content_container.grid_columnconfigure(0, weight=1)
#         self.content_container.grid_rowconfigure(0, weight=1)

#         self.frames = {
#             "DASHBOARD": DashboardFrame(self.content_container),
#             "POS": POSFrame(self.content_container),
#             "ITEMS": ItemsFrame(self.content_container),
#             "TIFFIN": TiffinFrame(self.content_container)
#         }

#         for frame in self.frames.values():
#             frame.grid(row=0, column=0, sticky="nsew")

#     def select_frame(self, name):
#         buttons = {
#             "DASHBOARD": self.btn_dash,
#             "POS": self.btn_pos,
#             "ITEMS": self.btn_items,
#             "TIFFIN": self.btn_tiffin
#         }

#         for btn_name, btn in buttons.items():
#             if btn_name == name:
#                 btn.configure(fg_color="#fef2f2", text_color="#dc2626")  # Active red theme accent
#             else:
#                 btn.configure(fg_color="transparent", text_color="#64748b")

#         for frame_name, frame in self.frames.items():
#             if frame_name == name:
#                 frame.grid(row=0, column=0, sticky="nsew")
#                 if hasattr(frame, "load_items"):
#                     frame.load_items()
#                 elif hasattr(frame, "load_data"):
#                     frame.load_data()
#             else:
#                 frame.grid_forget()

# if __name__ == "__main__":
#     app = CloudKitchenApp()
#     app.mainloop()


import customtkinter as ctk
import sqlite3
import os
import subprocess
import sys
import tempfile
import threading
from tkinter import messagebox
from PIL import Image
import database
import requests
import sync_config
from version import APP_VERSION

if getattr(sys, "frozen", False):
    # Bundled read-only assets (icon, logo) live inside PyInstaller's
    # extraction dir (sys._MEIPASS), not next to the .exe - the writable
    # runtime files (kitchen.db, device_id.txt) still live next to the
    # .exe and are handled separately by database.py's own BASE_DIR.
    BASE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
from pos_frame import POSFrame
from items_frame import ItemsFrame
from tiffin_frame import TiffinFrame
from dashboard_frame import DashboardFrame
from orders_frame import OrdersFrame
from sync.sync_worker import SyncWorker

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green")

class CloudKitchenApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Initialize Database
        database.init_db()

        # Start background sync (push local changes / pull remote changes)
        self.sync_engine = SyncWorker()
        self.sync_engine.start()
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.title("Farm To Plate - Management System")
        self.geometry("1280x800")
        self.minsize(1100, 700)
        self.configure(fg_color="#f4f6f0")  # Organic light background

        # Title bar / taskbar icon
        icon_path = os.path.join(BASE_DIR, "ftp.ico")
        if os.path.exists(icon_path):
            try:
                self.iconbitmap(icon_path)
            except Exception as e:
                print("Error loading window icon:", e)

        # Configure Main Layout
        self.grid_columnconfigure(0, weight=0, minsize=240)  # Sidebar
        self.grid_columnconfigure(1, weight=1)               # Content Area
        self.grid_rowconfigure(0, weight=1)

        self.logo_image_path = os.path.join(BASE_DIR, "ftp.jpeg")

        self.setup_sidebar()
        self.setup_content_area()

        # Default View
        self.select_frame("DASHBOARD")

    def setup_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(
            self, 
            width=240, 
            corner_radius=0, 
            fg_color="#ffffff", 
            border_width=1, 
            border_color="#e2e8f0"
        )
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(6, weight=1)

        # Brand Header with ftp.jpeg Logo
        logo_container = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        logo_container.grid(row=0, column=0, padx=15, pady=(20, 15), sticky="ew")

        if os.path.exists(self.logo_image_path):
            try:
                raw_img = Image.open(self.logo_image_path)
                ctk_logo = ctk.CTkImage(light_image=raw_img, dark_image=raw_img, size=(55, 55))
                logo_img_lbl = ctk.CTkLabel(logo_container, image=ctk_logo, text="")
                logo_img_lbl.pack(side="left", padx=(0, 8))
            except Exception as e:
                print("Error loading logo:", e)

        brand_text_frame = ctk.CTkFrame(logo_container, fg_color="transparent")
        brand_text_frame.pack(side="left")

        ctk.CTkLabel(
            brand_text_frame, 
            text="FARM TO PLATE", 
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#1b4332"
        ).pack(anchor="w")

        ctk.CTkLabel(
            brand_text_frame, 
            text="Fresh Kitchen Suite", 
            font=ctk.CTkFont(size=10, weight="bold"),
            text_color="#2d6a4f"
        ).pack(anchor="w")

        # Sidebar Nav Buttons
        self.btn_dash = self.create_nav_button("📊  Dashboard", "DASHBOARD", row=1)
        self.btn_orders = self.create_nav_button("📋  Orders", "ORDERS", row=2)
        self.btn_pos = self.create_nav_button("🛒  POS Orders", "POS", row=3)
        self.btn_items = self.create_nav_button("🍲  Menu Items", "ITEMS", row=4)
        self.btn_tiffin = self.create_nav_button("🍱  Tiffin Services", "TIFFIN", row=5)

        # Update Footer
        update_footer = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        update_footer.grid(row=7, column=0, padx=15, pady=(0, 15), sticky="ew")

        ctk.CTkLabel(
            update_footer, text=f"Version {APP_VERSION}",
            font=ctk.CTkFont(size=10), text_color="#94a3b8"
        ).pack(anchor="w", pady=(0, 4))

        self.btn_update = ctk.CTkButton(
            update_footer, text="Check for Updates", height=32, corner_radius=8,
            fg_color="transparent", text_color="#526156", hover_color="#f1f5f9",
            border_width=1, border_color="#e2e8f0", font=ctk.CTkFont(size=12),
            command=self.check_for_updates
        )
        self.btn_update.pack(fill="x")

    def create_nav_button(self, text, frame_key, row):
        btn = ctk.CTkButton(
            self.sidebar_frame, text=text, font=ctk.CTkFont(size=13, weight="bold"),
            height=42, corner_radius=10, anchor="w", fg_color="transparent", text_color="#526156",
            hover_color="#e8f5e9", command=lambda: self.select_frame(frame_key)
        )
        btn.grid(row=row, column=0, padx=12, pady=4, sticky="ew")
        return btn

    def setup_content_area(self):
        self.content_container = ctk.CTkFrame(self, fg_color="transparent")
        self.content_container.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
        self.content_container.grid_columnconfigure(0, weight=1)
        self.content_container.grid_rowconfigure(0, weight=1)

        self.frames = {
            "DASHBOARD": DashboardFrame(self.content_container, logo_path=self.logo_image_path),
            "ORDERS": OrdersFrame(self.content_container, logo_path=self.logo_image_path),
            "POS": POSFrame(self.content_container, logo_path=self.logo_image_path),
            "ITEMS": ItemsFrame(self.content_container, logo_path=self.logo_image_path),
            "TIFFIN": TiffinFrame(self.content_container, logo_path=self.logo_image_path)
        }

        for frame in self.frames.values():
            frame.grid(row=0, column=0, sticky="nsew")

    def select_frame(self, name):
        buttons = {
            "DASHBOARD": self.btn_dash,
            "ORDERS": self.btn_orders,
            "POS": self.btn_pos,
            "ITEMS": self.btn_items,
            "TIFFIN": self.btn_tiffin
        }

        for btn_name, btn in buttons.items():
            if btn_name == name:
                btn.configure(fg_color="#e8f5e9", text_color="#1b4332")
            else:
                btn.configure(fg_color="transparent", text_color="#526156")

        for frame_name, frame in self.frames.items():
            if frame_name == name:
                frame.grid(row=0, column=0, sticky="nsew")
                if hasattr(frame, "load_items"):
                    frame.load_items()
                elif hasattr(frame, "load_orders"):
                    frame.load_orders()
                elif hasattr(frame, "load_subscriptions"):
                    frame.load_subscriptions()
                elif hasattr(frame, "load_data"):
                    frame.load_data()
            else:
                frame.grid_forget()

    def on_closing(self):
        self.sync_engine.stop()
        self.destroy()

    def check_for_updates(self):
        self.btn_update.configure(text="Checking...", state="disabled")
        threading.Thread(target=self._check_for_updates_worker, daemon=True).start()

    def _check_for_updates_worker(self):
        try:
            resp = requests.get(f"{sync_config.SYNC_SERVER_URL}/api/v1/version", timeout=15)
            resp.raise_for_status()
            data = resp.json()
            latest_version = data["latest_version"]
            download_url = data["download_url"]
        except Exception as e:
            self.after(0, lambda: self._update_check_failed(str(e)))
            return

        if _version_tuple(latest_version) > _version_tuple(APP_VERSION):
            self.after(0, lambda: self._update_available(latest_version, download_url))
        else:
            self.after(0, self._up_to_date)

    def _update_check_failed(self, error):
        self.btn_update.configure(text="Check for Updates", state="normal")
        messagebox.showerror("Update Check Failed", f"Could not check for updates:\n{error}")

    def _up_to_date(self):
        self.btn_update.configure(text="Check for Updates", state="normal")
        messagebox.showinfo("Up to Date", f"You're running the latest version ({APP_VERSION}).")

    def _update_available(self, latest_version, download_url):
        self.btn_update.configure(text="Check for Updates", state="normal")
        if messagebox.askyesno(
            "Update Available",
            f"Version {latest_version} is available (you have {APP_VERSION}).\n\n"
            "Update now? The app will close and reopen automatically."
        ):
            self.btn_update.configure(text="Downloading...", state="disabled")
            threading.Thread(target=self._download_and_install, args=(download_url,), daemon=True).start()

    def _download_and_install(self, download_url):
        try:
            installer_path = os.path.join(tempfile.gettempdir(), "FarmToPlate_Setup.exe")
            with requests.get(download_url, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(installer_path, "wb") as f:
                    for chunk in r.iter_content(chunk_size=1024 * 256):
                        f.write(chunk)
        except Exception as e:
            self.after(0, lambda: self._update_check_failed(str(e)))
            return

        self.after(0, lambda: self._launch_installer_and_exit(installer_path))

    def _launch_installer_and_exit(self, installer_path):
        # Give this process a moment to fully exit (releasing its file
        # locks) before the installer tries to overwrite FarmToPlate.exe.
        subprocess.Popen(
            f'cmd /c timeout /t 2 /nobreak >nul && "{installer_path}" /VERYSILENT /SUPPRESSMSGBOXES /NORESTART',
            shell=True, creationflags=subprocess.CREATE_NO_WINDOW,
        )
        self.on_closing()


def _version_tuple(v):
    try:
        return tuple(int(p) for p in v.strip().split("."))
    except ValueError:
        return (0,)


if __name__ == "__main__":
    app = CloudKitchenApp()
    app.mainloop()