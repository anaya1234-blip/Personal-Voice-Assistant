
import speech_recognition as sr
import sounddevice as sd


def listen():
    """Capture voice and convert it into text."""

    recognizer = sr.Recognizer()

    try:
        print("Listening... Speak now!")

        # Record audio from microphone
        audio_data = sd.rec(
            int(5 * 16000),
            samplerate=16000,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        print("Recognizing your voice...")

        # Convert recorded audio into SpeechRecognition format
        audio_bytes = audio_data.tobytes()

        audio = sr.AudioData(
            audio_bytes,
            sample_rate=16000,
            sample_width=2
        )

        text = recognizer.recognize_google(audio)

        print("You said:", text)

        return text.lower()

    except sr.UnknownValueError:
        print("Sorry, I could not understand your voice.")
        return None

    except sr.RequestError:
        print("Speech recognition service is unavailable. Check your internet connection.")
        return None

    except Exception as error:
        print("Microphone error:", error)
        return None


if __name__ == "__main__":
    result = listen()
    print("Recognized Text:", result)
