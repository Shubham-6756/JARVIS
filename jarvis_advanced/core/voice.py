import pyttsx3
import threading

try:
    engine = pyttsx3.init()
except Exception as e:
    print(f"Failed to initialize pyttsx3: {e}")
    engine = None

def _speak_thread(text):
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"Voice playback failed: {e}")

def speak(text):
    """Convert text to speech in a background thread to prevent UI freezing."""
    print(f"Jarvis Voice: {text}")
    threading.Thread(target=_speak_thread, args=(text,), daemon=True).start()
