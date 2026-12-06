
import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Set speaking speed
engine.setProperty("rate", 170)

# Set voice volume
engine.setProperty("volume", 1.0)


def speak(text):
    """Convert text into speech."""
    engine.say(text)
    engine.runAndWait()


if __name__ == "__main__":
    speak("Hello! I am your personal voice assistant.")
