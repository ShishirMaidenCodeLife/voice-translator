# Voice Translator

A small command-line voice translator built with free Google APIs:

- **Speech-to-text** via Google's Web Speech API (through `SpeechRecognition`)
- **Translation** via Google Translate's free, unofficial endpoint (no API key needed)
- **Text-to-speech** via Google Text-to-Speech (`gTTS`)

## Setup

```bash
pip install -r requirements.txt
```

On Windows, PyAudio may need a prebuilt wheel if `pip install pyaudio` fails:

```bash
pip install pipwin
pipwin install pyaudio
```

## Usage

```bash
python main.py --from en-US --to es
```

Speak into your microphone when prompted. The app transcribes your speech,
translates it, prints the result, and reads the translation aloud.

## Project layout

- `translator.py` — text translation via Google Translate's free endpoint
- `speech_io.py` — microphone input (speech-to-text) and audio output (text-to-speech)
- `main.py` — command-line entry point tying everything together
