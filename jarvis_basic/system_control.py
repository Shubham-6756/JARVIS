import os

try:
    import pyautogui
except ImportError:
    pyautogui = None
    print("pyautogui library is missing. Install via 'pip install pyautogui' for full PC control.")

def volume_up(clicks=5):
    if pyautogui:
        for _ in range(clicks):
            pyautogui.press('volumeup')
        return "Volume increased."
    return "Error: pyautogui module is missing."

def volume_down(clicks=5):
    if pyautogui:
        for _ in range(clicks):
            pyautogui.press('volumedown')
        return "Volume decreased."
    return "Error: pyautogui module is missing."

def mute_volume():
    if pyautogui:
        pyautogui.press('volumemute')
        return "System volume muted."
    return "Error: pyautogui module is missing."

def shutdown_pc():
    # 15 seconds timer so user can cancel if requested by mistake
    os.system("shutdown /s /t 15")
    return "Warning: Shutting down the PC in 15 seconds. Say 'cancel shutdown' to abort."

def restart_pc():
    os.system("shutdown /r /t 15")
    return "Warning: Restarting the PC in 15 seconds. Say 'abort' or 'cancel shutdown' to stop."

def cancel_shutdown():
    os.system("shutdown /a")
    return "Shutdown or restart process has been stopped."
