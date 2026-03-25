import customtkinter as ctk
from gui.themes import COLORS, FONTS
from core.command_router import process_command
from core.voice import speak

class ChatPanel(ctk.CTkFrame):
    def __init__(self, master, app_controller):
        super().__init__(master, corner_radius=10, fg_color=COLORS["bg_panel"])
        self.app_controller = app_controller
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1) # The chat display expands
        
        # Chat display area (Scrollable)
        self.chat_display = ctk.CTkScrollableFrame(self, fg_color=COLORS["bg_panel"])
        self.chat_display.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        self.chat_display.grid_columnconfigure(0, weight=1)

        # Bottom Input Area
        self.input_frame = ctk.CTkFrame(self, height=60, fg_color=COLORS["bg_card"], corner_radius=20)
        self.input_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 20))
        self.input_frame.grid_columnconfigure(0, weight=1)
        
        self.entry_box = ctk.CTkEntry(self.input_frame, placeholder_text="Type a message or command...", 
                                      border_width=0, fg_color="transparent", font=FONTS["body"])
        self.entry_box.grid(row=0, column=0, sticky="ew", padx=20, pady=15)
        self.entry_box.bind("<Return>", self.send_message)

        # Mic Button
        self.btn_mic = ctk.CTkButton(self.input_frame, text="Mic", width=50, fg_color=COLORS["bg_dark"], 
                                     hover_color=COLORS["mic_active"], command=self.start_voice_input)
        self.btn_mic.grid(row=0, column=1, padx=5, pady=10)

        # Send Button
        self.btn_send = ctk.CTkButton(self.input_frame, text="Send", width=60, fg_color=COLORS["accent_cyan"], 
                                      text_color="black", hover_color=COLORS["button_hover"], command=lambda: self.send_message(None))
        self.btn_send.grid(row=0, column=2, padx=(5, 15), pady=10)
        
        self.msg_count = 0

        # Initial Intro Message
        self.add_message("Hello Sir. Phase 3 AI and Voice features are fully active. Click 'Mic' to speak!", sender="jarvis")

    def start_voice_input(self):
        from core.speech_to_text import listen_in_background
        
        # UI update on main thread
        self.btn_mic.configure(state="disabled", fg_color=COLORS["mic_active"])
        self.entry_box.delete(0, 'end')
        
        listen_in_background(self.on_voice_finished, self.on_voice_status)

    def on_voice_status(self, status_msg):
        self.after(0, lambda: self._update_placeholder(status_msg))

    def _update_placeholder(self, status):
        self.entry_box.delete(0, 'end')
        self.entry_box.configure(placeholder_text=status)

    def on_voice_finished(self, text):
        self.after(0, lambda: self._handle_voice_result(text))
        
    def _handle_voice_result(self, text):
        # Reset UI
        self.btn_mic.configure(state="normal", fg_color=COLORS["bg_dark"])
        self.entry_box.configure(placeholder_text="Type a message or command...")
        
        if text:
            self.entry_box.insert(0, text)
            self.send_message()

    def handle_ai_response(self, response_text):
        # Update GUI on main thread
        self.after(0, lambda: self._gui_show_response(response_text))
        
    def _gui_show_response(self, response_text):
        self.add_message(response_text, sender="jarvis")
        # Speak the response using background voice thread
        speak(response_text)

    def send_message(self, event=None):
        msg = self.entry_box.get()
        if not msg.strip():
            return
            
        self.add_message(msg, sender="user")
        self.entry_box.delete(0, 'end')
        
        # Route logic through core process command with callback
        process_command(msg, self.handle_ai_response)

    def add_message(self, text, sender="user"):
        bubble_color = COLORS["accent_blue"] if sender == "user" else COLORS["bg_card"]
        text_color = "white" if sender == "user" else COLORS["text_main"]
        align = "e" if sender == "user" else "w"
        
        # Message frame wrapper to handle alignment
        msg_wrapper = ctk.CTkFrame(self.chat_display, fg_color="transparent")
        msg_wrapper.grid(row=self.msg_count, column=0, sticky="ew", pady=5)
        msg_wrapper.grid_columnconfigure(0, weight=1)
        
        # The actual message bubble
        bubble = ctk.CTkLabel(msg_wrapper, text=text, fg_color=bubble_color, text_color=text_color,
                              corner_radius=15, padx=15, pady=10, font=FONTS["bubble"], 
                              wraplength=600, justify="left")
        
        if align == "e":
            bubble.pack(side="right", padx=(50, 5))
        else:
            bubble.pack(side="left", padx=(5, 50))
            
        self.msg_count += 1
        
        # Scroll to bottom hack
        self.chat_display._parent_canvas.yview_moveto(1.0)
