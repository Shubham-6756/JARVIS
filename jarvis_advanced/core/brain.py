import os
from openai import OpenAI
import threading
from core.memory import save_chat

current_mode = "General"

MODES = {
    "General": "You are Jarvis, a highly intelligent AI assistant. Keep responses short.",
    "Study": "You are Jarvis, a study assistant. Explain complex topics simply, provide organized syllabus breakdowns, test questions, and notes.",
    "Coding": "You are Jarvis, an expert software engineer. Provide logic explanations, perform code reviews, and debug C++ and Python.",
    "Robotics": "You are Jarvis, a Robotics Mentor. Suggest Arduino projects, explain sensor workings, act as an ROS expert, and talk strictly about robotics hardware."
}

def set_mode(mode_name):
    global current_mode
    if mode_name in MODES:
        current_mode = mode_name

def load_api_key():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    api_file_path = os.path.join(current_dir, "..", "data", "api.txt")
    
    try:
        with open(api_file_path, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    key = line
                    if key != "YOUR_API_KEY_HERE":
                        return key
    except FileNotFoundError:
        pass
    return None

def ask_ai_sync(prompt):
    """Send prompt to Gemini (via OpenRouter) synchronously."""
    api_key = load_api_key()
    if not api_key:
        return "Sir, my AI API key is missing. Please add it to jarvis_advanced/data/api.txt"
        
    # Persist the user input
    save_chat("user", prompt)
    
    try:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        
        system_prompt = MODES.get(current_mode, MODES["General"])
        
        response = client.chat.completions.create(
            model="google/gemini-2.0-flash-001",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ]
        )
        
        clean_response = response.choices[0].message.content.replace('*', '')
        
        # Persist the AI output
        save_chat("jarvis", clean_response)
        
        return clean_response
    except Exception as e:
        return f"I encountered an error connecting to my AI brain: {e}"

def ask_ai_async(prompt, callback):
    """Fetch AI response in background, then call the callback function to prevent UI freezing."""
    def worker():
        response = ask_ai_sync(prompt)
        callback(response)
        
    threading.Thread(target=worker, daemon=True).start()
