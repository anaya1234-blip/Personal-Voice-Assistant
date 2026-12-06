
import subprocess
import webbrowser
from datetime import datetime
from urllib.parse import quote


def perform_action(action, speak):
    """Perform the action based on the command."""

    if action == "greeting":
        speak("Hello! How can I help you?")

    elif action == "time":
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")

    elif action == "date":
        current_date = datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {current_date}")

    elif action == "open_notepad":
        subprocess.Popen("notepad.exe")
        speak("Opening Notepad")

    elif action == "open_calculator":
        subprocess.Popen("calc.exe")
        speak("Opening Calculator")

    elif action == "open_browser":
        webbrowser.open("https://www.google.com")
        speak("Opening browser")

    elif action == "search":
        speak("What would you like to search?")
        return "search"

    elif action == "exit":
        speak("Goodbye! Have a nice day.")
        return "exit"

    else:
        speak("Sorry, I did not understand that command.")

    return None
