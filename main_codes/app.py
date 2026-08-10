import customtkinter as ctk
import os
import database
from pos_frame import POSFrame
from items_frame import ItemsFrame
from tiffin_frame import TiffinFrame

# Set modern style defaults
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class CloudKitchenApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Initialize Database
        database.init_db()

        # Window Settings
        self.title("Cloud Kitchen Management System")
        self.geometry("1100x680")
        self.minsize(1000, 600)

        # Configure Grid Layout
        self.grid_columnconfigure(0, weight=0, minsize=220) # Sidebar
        self.grid_columnconfigure(1, weight=1)              # Content
        self.grid_rowconfigure(0, weight=1)

        self.setup_sidebar()
        self.setup_content_area()

        # Select POS by default
        self.select_frame("POS")

    def setup_sidebar(self):
        # Sidebar Frame
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        # Sidebar Title
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="CLOUD KITCHEN", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.tag_label = ctk.CTkLabel(self.sidebar_frame, text="Fresh & Quality Food", font=ctk.CTkFont(size=12, slant="italic"), text_color="gray")
        self.tag_label.grid(row=1, column=0, padx=20, pady=(0, 20))

        # Navigation Buttons
        self.btn_pos = ctk.CTkButton(
            self.sidebar_frame, 
            text="Place Orders (POS)", 
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            corner_radius=8,
            anchor="w",
            command=lambda: self.select_frame("POS")
        )
        self.btn_pos.grid(row=2, column=0, padx=15, pady=10, sticky="ew")

        self.btn_items = ctk.CTkButton(
            self.sidebar_frame, 
            text="Manage Food Items", 
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            corner_radius=8,
            anchor="w",
            command=lambda: self.select_frame("ITEMS")
        )
        self.btn_items.grid(row=3, column=0, padx=15, pady=10, sticky="ew")

        self.btn_tiffin = ctk.CTkButton(
            self.sidebar_frame, 
            text="Tiffin Services", 
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            corner_radius=8,
            anchor="w",
            command=lambda: self.select_frame("TIFFIN")
        )
        self.btn_tiffin.grid(row=4, column=0, padx=15, pady=10, sticky="ew")

        # Theme Switcher
        self.theme_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.theme_label.grid(row=5, column=0, padx=20, pady=(10, 0), sticky="w")
        self.theme_option = ctk.CTkOptionMenu(self.sidebar_frame, values=["Dark", "Light", "System"], command=self.change_theme)
        self.theme_option.grid(row=6, column=0, padx=20, pady=(5, 20), sticky="ew")

    def setup_content_area(self):
        # Container frame for panels
        self.content_container = ctk.CTkFrame(self, fg_color="transparent")
        self.content_container.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.content_container.grid_columnconfigure(0, weight=1)
        self.content_container.grid_rowconfigure(0, weight=1)

        # Initialize Frames
        self.frames = {
            "POS": POSFrame(self.content_container),
            "ITEMS": ItemsFrame(self.content_container),
            "TIFFIN": TiffinFrame(self.content_container)
        }

        # Place them in grid
        for frame in self.frames.values():
            frame.grid(row=0, column=0, sticky="nsew")

    def select_frame(self, name):
        # Configure button colors/states
        self.btn_pos.configure(fg_color=("#3b82f6", "#1d4ed8") if name == "POS" else "transparent")
        self.btn_items.configure(fg_color=("#3b82f6", "#1d4ed8") if name == "ITEMS" else "transparent")
        self.btn_tiffin.configure(fg_color=("#3b82f6", "#1d4ed8") if name == "TIFFIN" else "transparent")

        # Bring frame to front
        for frame_name, frame in self.frames.items():
            if frame_name == name:
                frame.grid(row=0, column=0, sticky="nsew")
                # Reload dynamic content on show
                if hasattr(frame, "load_items"):
                    frame.load_items()
                elif hasattr(frame, "load_subscriptions"):
                    frame.load_subscriptions()
            else:
                frame.grid_forget()

    def change_theme(self, mode):
        ctk.set_appearance_mode(mode)

if __name__ == "__main__":
    app = CloudKitchenApp()
    app.mainloop()
