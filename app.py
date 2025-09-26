import streamlit as st
from textblob import TextBlob
from googletrans import Translator
import speech_recognition as sr

st.title("Multilingual Text Sentiment Analysis")
st.write("Type text or use your microphone. Then translate and analyze sentiment.")

# --- Language selection ---
languages = {
    "English": "en",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Arabic": "ar",
    "Italian": "it",
    "Portuguese": "pt",
    "Turkish": "tr"
}
target_lang = st.selectbox("Translate to:", list(languages.keys()))

# Initialize session state
if "user_input" not in st.session_state:
    st.session_state.user_input = ""

# --- Text area (shared input) ---
user_input = st.text_area(
    "Enter your text here:",
    value=st.session_state.user_input,
    key="text_area"
)

# --- Microphone input ---
if st.button("Use Microphone"):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.write("Listening... Speak now")
        audio = r.listen(source)
        try:
            spoken_text = r.recognize_google(audio)
            # Append to session state
            if st.session_state.user_input:
                st.session_state.user_input += " " + spoken_text
            else:
                st.session_state.user_input = spoken_text
            st.write("You said:", spoken_text)
        except Exception as e:
            st.write("Could not understand audio. Try again.")

# --- Analyze button ---
if st.button("Analyze"):
    if st.session_state.user_input.strip():
        # Translation
        translator = Translator()
        translation = translator.translate(
            st.session_state.user_input, dest=languages[target_lang]
        )
        translated_text = translation.text

        # Sentiment Analysis
        blob = TextBlob(translated_text)
        sentiment = blob.sentiment

        st.subheader("Translated Text:")
        st.write(translated_text)

        st.subheader("Sentiment Analysis:")
        st.write(f"Polarity: {sentiment.polarity:.2f}")
        st.write(f"Subjectivity: {sentiment.subjectivity:.2f}")

        if sentiment.polarity > 0:
            st.write("Overall Sentiment: Positive 😊")
        elif sentiment.polarity < 0:
            st.write("Overall Sentiment: Negative 😞")
        else:
            st.write("Overall Sentiment: Neutral 😐")
    else:
        st.write("Please provide text via typing or microphone.")
