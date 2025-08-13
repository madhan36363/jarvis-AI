import subprocess
from modules.voice_engine import speak
from modules.finder import find_exe

def launch_app(name, exe):
    speak(f"Opening {name}.")
    path = find_exe(exe)
    if path:
        subprocess.Popen([path])
    else:
        speak(f"Sorry, I couldn't find {name} on this system.")

def execute_command(command):
    command = command.lower()

    if "open telegram" in command:
        launch_app("Telegram", "telegram.exe")

    elif "open brave" in command:
        launch_app("Brave", "brave.exe")

    elif "open chrome" in command:
        launch_app("Chrome", "chrome.exe")

    elif "open vs code" in command or "open code" in command:
        launch_app("Visual Studio Code", "code.exe")

    elif "study mode" in command:
        speak("Activating Study Mode. Closing distractions and opening VS Code.")
        subprocess.run("taskkill /f /im chrome.exe", shell=True)
        launch_app("Visual Studio Code", "code.exe")

    else:
        speak("I don't recognize that command.")
