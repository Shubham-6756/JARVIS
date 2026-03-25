import customtkinter as ctk
from gui.app_window import AppWindow

def main():
    # Set appearance matching the dark futuristic theme
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    app = AppWindow()
    app.mainloop()

if __name__ == "__main__":
    main()
