import customtkinter as ctk
import datetime
from gui.themes import COLORS, FONTS

class HomeDashboard(ctk.CTkFrame):
    def __init__(self, master, app_controller):
        super().__init__(master, corner_radius=10, fg_color=COLORS["bg_panel"])
        self.app_controller = app_controller
        
        for i in range(3):
            self.grid_columnconfigure(i, weight=1)
        self.grid_rowconfigure((1, 2), weight=1)

        # Welcome Text Header
        self.welcome_label = ctk.CTkLabel(self, text="Welcome back, Sir.", font=FONTS["heading"], text_color=COLORS["text_main"])
        self.welcome_label.grid(row=0, column=0, columnspan=2, padx=30, pady=(30, 5), sticky="w")
        
        self.time_label = ctk.CTkLabel(self, text=self.get_current_time(), font=FONTS["subheading"], text_color=COLORS["accent_cyan"])
        self.time_label.grid(row=0, column=2, padx=30, pady=(30, 5), sticky="e")
        
        # Start the live clock
        self.update_live_time()

        # Top Mode Cards
        self.create_card("Study Assistant", "Syllabus, Notes & Revisions", 1, 0, "I need help studying. Give me a study plan.")
        self.create_card("Coding Helper", "Python, C++, Debugging", 1, 1, "Act as my coding assistant. Help me write Python code.")
        self.create_card("Robotics Mentor", "Arduino, Sensors, ROS", 1, 2, "Suggest an advanced robotics project using Arduino.")
        
        # Bottom Toolkit Cards
        self.create_card("Launch Chrome", "Open Web Browser", 2, 0, "open chrome")
        self.create_card("Launch Code", "Open Visual Studio Code", 2, 1, "open vscode")
        self.create_card("Open YouTube", "Watch Robotics Videos", 2, 2, "open youtube")

    def get_current_time(self):
        # Added Seconds to show it is live
        return datetime.datetime.now().strftime("%I:%M:%S %p | %b %d, %Y")

    def update_live_time(self):
        if hasattr(self, 'time_label'):
            self.time_label.configure(text=self.get_current_time())
            self.after(1000, self.update_live_time)

    def create_card(self, title, subtitle, row, col, command_text):
        card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=15, cursor="hand2")
        card.grid(row=row, column=col, padx=20, pady=20, sticky="nsew")
        
        lbl_title = ctk.CTkLabel(card, text=title, font=FONTS["subheading"], text_color=COLORS["accent_cyan"], cursor="hand2")
        lbl_title.pack(pady=(20, 5), padx=20, anchor="w")
        
        lbl_sub = ctk.CTkLabel(card, text=subtitle, font=FONTS["small"], text_color=COLORS["text_dim"], cursor="hand2")
        lbl_sub.pack(pady=(0, 20), padx=20, anchor="w")
        
        # Bind clicks to trigger actions
        action = lambda e, cmd=command_text: self.execute_card_action(cmd)
        card.bind("<Button-1>", action)
        lbl_title.bind("<Button-1>", action)
        lbl_sub.bind("<Button-1>", action)
        
        return card

    def execute_card_action(self, cmd):
        """Switches to the chat screen and auto-executes the command."""
        self.app_controller.show_chat()
        chat_screen = self.app_controller.chat_screen
        
        # Auto fill and send
        chat_screen.entry_box.delete(0, 'end')
        chat_screen.entry_box.insert(0, cmd)
        chat_screen.send_message()
