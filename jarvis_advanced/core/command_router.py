from core.commands import open_app, get_time, get_date
import core.system_control as system_control
from core.brain import ask_ai_async
import sys

def process_command(text, response_callback):
    """
    Evaluates the command. If local, triggers callback immediately.
    If AI is needed, starts background thread and triggers callback when done.
    """
    lower_text = text.lower().strip()
    
    # Exit commands
    if lower_text in ['exit', 'quit', 'stop', 'bye']:
        sys.exit() 
    
    # PC Control Commands
    if 'volume up' in lower_text or 'increase volume' in lower_text:
        response_callback(system_control.volume_up())
        return
    if 'volume down' in lower_text or 'decrease volume' in lower_text:
        response_callback(system_control.volume_down())
        return
    if 'mute' in lower_text:
        response_callback(system_control.mute_volume())
        return
    if 'shutdown pc' in lower_text or 'turn off pc' in lower_text or 'shut down pc' in lower_text:
        response_callback(system_control.shutdown_pc())
        return
    if 'restart pc' in lower_text:
        response_callback(system_control.restart_pc())
        return
    if 'cancel shutdown' in lower_text or 'abort shutdown' in lower_text or 'stop shutdown' in lower_text:
        response_callback(system_control.cancel_shutdown())
        return
    
    # Time and Date commands
    if 'time' in lower_text:
        response_callback(get_time())
        return
        
    if 'date' in lower_text:
        response_callback(get_date())
        return
        
    # Open application command
    if lower_text.startswith('open '):
        app_name = lower_text.replace('open ', '', 1)
        response_callback(open_app(app_name))
        return
        
    # Fallback to AI Brain
    ask_ai_async(text, response_callback)
