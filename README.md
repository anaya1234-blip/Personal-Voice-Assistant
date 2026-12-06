# Personal Voice Assistant

## Project Overview
Personal Voice Assistant is a Python-based application that allows users to interact with their computer through voice commands.

It captures voice input, converts speech into text, identifies the requested command, performs the relevant action, and responds through speech.

## Features
- Speech-to-Text conversion
- Text-to-Speech responses
- Open Notepad
- Open Calculator
- Open Google in browser
- Search queries on Google
- Tell current time and date
- Basic error handling

## Technologies Used
- Python 3.14
- SpeechRecognition
- SoundDevice
- NumPy
- pyttsx3

## Project Structure
```text
Personal_Voice_Assistant/
├── assets/
├── main.py
├── voice_input.py
├── voice_output.py
├── commands.py
├── actions.py
├── utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Sample Voice Commands
- Hello
- What is the time?
- Tell me today's date
- Open Notepad
- Open Calculator
- Open Browser
- Search Python tutorials
- Exit

## Author
Personal Voice Assistant - Python Project