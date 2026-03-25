import customtkinter as ctk
from gui.themes import COLORS, FONTS
from gui.home_dashboard import HomeDashboard
from gui.chat_panel import ChatPanel

class AppWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Jarvis AI Assistant")
        self.geometry("1100x700")
        self.configure(fg_color=COLORS["bg_dark"])

        # Grid setup
        self.grid_columnconfigure(1, weight=1) # Main area expands
        self.grid_rowconfigure(0, weight=1)

        # 1. Left Sidebar
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COLORS["bg_panel"])
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(5, weight=1) # Pushes anything below it down

        self.logo_label = ctk.CTkLabel(self.sidebar, text="JARVIS AI", font=("Roboto", 26, "bold"), text_color=COLORS["accent_cyan"])
        self.logo_label.grid(row=0, column=0, padx=20, pady=(30, 10))

        self.status_label = ctk.CTkLabel(self.sidebar, text="● Online", font=FONTS["small"], text_color=COLORS["accent_cyan"])
        self.status_label.grid(row=1, column=0, padx=20, pady=(0, 30))

        # Navigation Buttons
        self.btn_home = self.create_nav_button("Home", self.show_home, 2)
        self.btn_chat = self.create_nav_button("AI Chat", self.show_chat, 3)
        self.btn_history = self.create_nav_button("History", self.show_coming_soon, 4) 
        
        lbl_mode = ctk.CTkLabel(self.sidebar, text="AI Mode:", text_color=COLORS["text_dim"], font=FONTS["small"])
        lbl_mode.grid(row=6, column=0, pady=(10, 0), padx=20, sticky="sw")
        
        self.mode_dropdown = ctk.CTkComboBox(self.sidebar, values=["General", "Study", "Coding", "Robotics"], 
                                             command=self.change_mode, fg_color=COLORS["bg_card"],
                                             border_color=COLORS["accent_blue"], dropdown_fg_color=COLORS["bg_card"])
        self.mode_dropdown.grid(row=7, column=0, pady=(5, 10), padx=20, sticky="ew")

        self.btn_settings = self.create_nav_button("Settings", self.show_coming_soon, 8) # Bottom aligned

        # 2. Main Content Area
        self.main_frame = ctk.CTkFrame(self, corner_radius=10, fg_color=COLORS["bg_panel"])
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)

        # Initialize Screens
        self.home_screen = HomeDashboard(self.main_frame, self)
        self.chat_screen = ChatPanel(self.main_frame, self)

        # Startup Screen
        self.show_home()

    def create_nav_button(self, text, command, row):
        btn = ctk.CTkButton(self.sidebar, text=text, fg_color="transparent", text_color=COLORS["text_main"],
                            hover_color=COLORS["bg_card"], anchor="w", font=FONTS["body"], 
                            command=command, height=40)
        btn.grid(row=row, column=0, pady=5, padx=20, sticky="ew")
        return btn

    def show_home(self):
        self.chat_screen.grid_forget()
        self.home_screen.grid(row=0, column=0, sticky="nsew")

    def show_chat(self):
        self.home_screen.grid_forget()
        self.chat_screen.grid(row=0, column=0, sticky="nsew")

    def show_coming_soon(self):
        self.show_chat()
        self.chat_screen.add_message("Sir, this screen will be unlocked in a future Premium Update.", sender="jarvis")
        
    def change_mode(self, new_mode):
        import core.brain as brain
        brain.set_mode(new_mode)
        # Notify user in Chat
        self.show_chat()
        self.chat_screen.add_message(f"Sir, I have switched my intelligence framework to **{new_mode}** mode.", sender="jarvis")

