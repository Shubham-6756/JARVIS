Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "C:\Users\cw\OneDrive\Documents\JARVIS\jarvis_advanced"
WshShell.Run "pythonw.exe main.py", 0, False
