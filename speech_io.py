"""Microphone speech-to-text and text-to-speech helpers."""

import os
import tempfile

import speech_recognition as sr
from gtts import gTTS
from playsound import playsound


def listen(language="en-US", timeout=5, phrase_time_limit=10):
    """Record from the default microphone and return the recognized text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)

    return recognizer.recognize_google(audio, language=language)


def speak(text, lang="en"):
    """Synthesize and play back text in the given language."""
    tts = gTTS(text=text, lang=lang)
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        temp_path = f.name

    try:
        tts.save(temp_path)
        playsound(temp_path)
    finally:
        os.remove(temp_path)
