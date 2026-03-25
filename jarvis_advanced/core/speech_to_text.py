import speech_recognition as sr
import threading

def listen_in_background(callback, status_callback=None):
    """
    Listens to the mic in a background thread.
    - status_callback(str): Updates the UI with current status (e.g. "Listening...")
    - callback(str): Passes the finalized text back to the main thread.
    """
    def worker():
        r = sr.Recognizer()
        with sr.Microphone() as source:
            if status_callback:
                status_callback("Adjusting for noise...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            
            if status_callback:
                status_callback("Listening...")
            
            try:
                # Listen for speech
                audio = r.listen(source, timeout=5, phrase_time_limit=15)
                if status_callback:
                    status_callback("Processing...")
                
                # Convert to text using Google's free API
                text = r.recognize_google(audio)
                callback(text)
            except sr.WaitTimeoutError:
                if status_callback:
                    status_callback("Timeout: No speech detected.")
                callback("")
            except sr.UnknownValueError:
                if status_callback:
                    status_callback("Could not understand audio.")
                callback("")
            except Exception as e:
                if status_callback:
                    status_callback(f"Mic error: {e}")
                callback("")

    threading.Thread(target=worker, daemon=True).start()
