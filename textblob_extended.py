from textblob import TextBlob
from googletrans import Translator

class ExtendedTextBlob(TextBlob):
    def translate_to_english(self):
        translator = Translator()
        translated = translator.translate(str(self), dest='en')
        return ExtendedTextBlob(translated.text)

if __name__ == "__main__":
    text = ExtendedTextBlob("Je déteste la programmation. Ce n'est pas du tout amusant!")
    print("Original Text:", text)
    translated_blob = text.translate_to_english()
    print("Translated Text:", translated_blob)
    print("Sentiment of Translated Text:", translated_blob.sentiment)