import os
import datetime

def open_app(app_name):
    """Open simple Windows applications."""
    app_name = app_name.lower().strip()
    
    if 'chrome' in app_name:
        os.system("start chrome")
        return "Opening Google Chrome."
    elif 'notepad' in app_name:
        os.system("start notepad")
        return "Opening Notepad."
    elif 'calculator' in app_name or 'calc' in app_name:
        os.system("start calc")
        return "Opening Calculator."
    elif 'vscode' in app_name or 'code' in app_name:
        os.system("code")
        return "Opening Visual Studio Code."
    elif 'youtube' in app_name:
        os.system("start https://www.youtube.com")
        return "Opening YouTube in browser."
    else:
        return f"I don't know how to open {app_name} yet, sir."

def get_time():
    """Return current time."""
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {now}."

def get_date():
    """Return current date."""
    today = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {today}."
