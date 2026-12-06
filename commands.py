
def process_command(command):
    """Identify the user's command."""

    command = command.lower()

    if "hello" in command or "hi" in command:
        return "greeting"

    elif "time" in command:
        return "time"

    elif "date" in command:
        return "date"

    elif "open notepad" in command:
        return "open_notepad"

    elif "open calculator" in command:
        return "open_calculator"

    elif "open browser" in command:
        return "open_browser"

    elif "search" in command:
        return "search"

    elif "exit" in command or "stop" in command:
        return "exit"

    else:
        return "unknown"
