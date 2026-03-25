import os
import json

HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "conversations.json")

def initialize_memory():
    os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w") as f:
            json.dump([], f)

def save_chat(role, content):
    """Appends a new conversation entry to long-term memory."""
    initialize_memory()
    with open(HISTORY_FILE, "r") as f:
        try:
            history = json.load(f)
        except json.JSONDecodeError:
            history = []
        
    history.append({"role": role, "content": content})
    
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def load_history():
    """Loads past conversation entries."""
    initialize_memory()
    with open(HISTORY_FILE, "r") as f:
        return json.load(f)
