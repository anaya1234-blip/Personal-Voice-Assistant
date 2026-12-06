
from datetime import datetime


def get_current_time():
    """Return the current time."""
    return datetime.now().strftime("%I:%M %p")


def get_current_date():
    """Return today's date."""
    return datetime.now().strftime("%d %B %Y")


def clean_text(text):
    """Clean and normalize user input."""
    return text.strip().lower()
