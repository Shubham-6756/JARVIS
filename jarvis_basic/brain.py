import os
from openai import OpenAI

def load_api_key():
    # Make sure we are looking in the right directory relative to this script
    current_dir = os.path.dirname(os.path.abspath(__file__))
    api_file_path = os.path.join(current_dir, "data", "api.txt")
    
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

def ask_ai(prompt):
    """Send prompt to Gemini (via OpenRouter) and get response."""
    api_key = load_api_key()
    if not api_key:
        return "Sir, my AI API key is missing. Please add it to the data/api.txt file."
    
    try:
        # Since the provided key is an OpenRouter key (sk-or-v1-...)
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        
        response = client.chat.completions.create(
            model="google/gemini-2.0-flash-001",
            messages=[
                {"role": "system", "content": "You are Jarvis, a helpful AI assistant. Give short and concise answers."},
                {"role": "user", "content": prompt}
            ]
        )
        
        clean_response = response.choices[0].message.content.replace('*', '')
        return clean_response
    except Exception as e:
        return f"I encountered an error connecting to my AI brain: {e}"
