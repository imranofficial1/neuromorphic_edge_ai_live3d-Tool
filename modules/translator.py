# modules/translator.py
from googletrans import Translator

def get_translator(language):
    translator = Translator()
    target_lang = "ta" if "Tamil" in language else "en"

    def translate_text(text):
        if target_lang == "en":
            return text
        try:
            translated = translator.translate(text, dest=target_lang)
            return translated.text
        except Exception:
            return text  # fallback if API fails
    return translate_text
