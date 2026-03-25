import pyttsx3

try:
    engine = pyttsx3.init()
    # Optional: configure voice properties here
except Exception as e:
    print(f"Failed to initialize pyttsx3: {e}")
    engine = None

def speak(text):
    """Convert text to speech."""
    print(f"Jarvis: {text}")
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"Voice playback failed: {e}")
