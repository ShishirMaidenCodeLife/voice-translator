"""Command-line voice translator: speak in one language, hear it in another."""

import argparse

from speech_io import listen, speak
from translator import TranslationError, translate_text


def run(source_lang, target_lang):
    print(f"Listening ({source_lang})... speak now.")
    try:
        heard = listen(language=source_lang)
    except Exception as exc:
        print(f"Could not understand audio: {exc}")
        return

    print(f"You said: {heard}")

    try:
        translated, _detected = translate_text(heard, target_lang, source_lang="auto")
    except TranslationError as exc:
        print(f"Translation failed: {exc}")
        return

    print(f"Translated ({target_lang}): {translated}")
    speak(translated, lang=target_lang)


def main():
    parser = argparse.ArgumentParser(description="Voice Translator (free Google APIs)")
    parser.add_argument("--from", dest="source_lang", default="en-US", help="Source speech language, e.g. en-US")
    parser.add_argument("--to", dest="target_lang", default="es", help="Target translation language code, e.g. es")
    args = parser.parse_args()

    run(args.source_lang, args.target_lang)


if __name__ == "__main__":
    main()
