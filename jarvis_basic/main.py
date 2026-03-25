import sys
from config import BOT_NAME
from voice import speak
from commands import open_app, get_time, get_date
from brain import ask_ai
import system_control

def process_command(text):
    text = text.lower().strip()
    
    # Exit commands
    if text in ['exit', 'quit', 'stop', 'bye']:
        speak("Goodbye, Sir. Shutting down systems.")
        sys.exit()
    
    # PC Control Commands
    if 'volume up' in text or 'increase volume' in text:
        speak(system_control.volume_up())
        return
    if 'volume down' in text or 'decrease volume' in text:
        speak(system_control.volume_down())
        return
    if 'mute' in text:
        speak(system_control.mute_volume())
        return
    if 'shutdown pc' in text or 'turn off pc' in text or 'shut down pc' in text:
        speak(system_control.shutdown_pc())
        return
    if 'restart pc' in text:
        speak(system_control.restart_pc())
        return
    if 'cancel shutdown' in text or 'abort shutdown' in text or 'stop shutdown' in text:
        speak(system_control.cancel_shutdown())
        return
    
    # Time and Date commands
    if 'time' in text:
        speak(get_time())
        return
        
    if 'date' in text:
        speak(get_date())
        return
        
    # Open application command
    if text.startswith('open '):
        app_name = text.replace('open ', '', 1)
        speak(open_app(app_name))
        return
        
    # Fallback to AI Brain if it's not a recognized local command
    if text:
        response = ask_ai(text)
        speak(response)

def main():
    print("=" * 40)
    print(f"       {BOT_NAME} System Initializing       ")
    print("=" * 40)
    
    speak(f"Hello Sir. {BOT_NAME} is online and ready.")
    
    while True:
        try:
            # Taking text input for level 1
            user_input = input("\nYou: ")
            if user_input:
                process_command(user_input)
        except KeyboardInterrupt:
            speak("\nGoodbye, Sir.")
            break
        except Exception as e:
            print(f"\nSystem Error: {e}")

if __name__ == "__main__":
    main()
