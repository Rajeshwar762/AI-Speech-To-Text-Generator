import streamlit as st
import speech_recognition as sr
import tempfile
import os

st.set_page_config(page_title="AI Speech-to-Text App")

st.title("🎤 AI Speech-to-Text Transcription App")

st.write("Convert speech into text using AI.")

# Language selection
languages = {
    "English (US)": "en-US",
    "English (India)": "en-IN",
    "Hindi": "hi-IN",
    "French": "fr-FR",
    "German": "de-DE"
}

selected_language = st.selectbox("🌍 Select Language", list(languages.keys()))
language_code = languages[selected_language]

# Choose input method
option = st.radio("Choose Input Method:", ("Upload Audio File", "Use Microphone"))

recognizer = sr.Recognizer()

# ================= FILE UPLOAD =================
if option == "Upload Audio File":
    audio_file = st.file_uploader("Upload WAV File", type=["wav"])

    if audio_file is not None:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(audio_file.read())
            tmp_path = tmp.name

        st.audio(audio_file, format="audio/wav")

        try:
            with sr.AudioFile(tmp_path) as source:
                st.info("Transcribing...")
                audio_data = recognizer.record(source)
                text = recognizer.recognize_google(audio_data, language=language_code)

            st.success("Transcription Completed ✅")
            st.text_area("📝 Transcribed Text:", text, height=200)

        except sr.UnknownValueError:
            st.error("Could not understand the audio.")
        except sr.RequestError:
            st.error("API request failed.")
        except Exception as e:
            st.error(f"Error: {e}")

        os.remove(tmp_path)

# ================= MICROPHONE =================
elif option == "Use Microphone":
    st.write("Click button and start speaking.")

    if st.button("🎙 Start Recording"):
        try:
            with sr.Microphone() as source:
                st.info("Adjusting for noise...")
                recognizer.adjust_for_ambient_noise(source, duration=1)

                st.info("Listening...")
                audio_data = recognizer.listen(source)

                st.info("Transcribing...")
                text = recognizer.recognize_google(audio_data, language=language_code)

                st.success("Transcription Completed ✅")
                st.text_area("📝 Transcribed Text:", text, height=200)

        except sr.UnknownValueError:
            st.error("Could not understand your speech.")
        except sr.RequestError:
            st.error("API request failed.")
        except Exception as e:
            st.error(f"Error: {e}")
