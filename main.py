
from voice_input import listen
from voice_output import speak
from commands import process_command
from actions import perform_action


def main():
    speak("Hello! I am your personal voice assistant.")
    speak("How can I help you?")

    while True:
        # Listen to user's voice
        user_command = listen()

        if not user_command:
            continue

        # Identify the command
        action = process_command(user_command)

        # Stop assistant if exit command is detected
        if action == "exit":
            perform_action(action, speak)
            break

        # Perform the requested action
        result = perform_action(action, speak)

        # Handle Google search
        if result == "search":
            search_query = listen()

            if search_query:
                import webbrowser
                from urllib.parse import quote

                search_url = "https://www.google.com/search?q=" + quote(search_query)
                webbrowser.open(search_url)
                speak("Here are your search results.")


if __name__ == "__main__":
    main()
