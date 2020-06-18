"""Free Google Translate text translation (no API key required)."""

import requests

GOOGLE_TRANSLATE_URL = "https://translate.googleapis.com/translate_a/single"


class TranslationError(Exception):
    pass


def translate_text(text, target_lang, source_lang="auto"):
    """Translate text using Google Translate's free endpoint.

    Returns a tuple of (translated_text, detected_source_language).
    """
    if not text or not text.strip():
        raise ValueError("text must not be empty")

    params = {
        "client": "gtx",
        "sl": source_lang,
        "tl": target_lang,
        "dt": "t",
        "q": text,
    }

    response = requests.get(GOOGLE_TRANSLATE_URL, params=params, timeout=10)
    if response.status_code != 200:
        raise TranslationError(
            f"Translation request failed with status {response.status_code}"
        )

    data = response.json()
    translated = "".join(segment[0] for segment in data[0])
    detected_lang = data[2] if len(data) > 2 else source_lang
    return translated, detected_lang
