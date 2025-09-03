import streamlit as st
from utils import get_tts_service, synthesize_text

# 🔑 Replace with your IBM Watson API details
API_KEY = "your-ibm-watson-api-key"
URL = "your-ibm-watson-url"

# Initialize TTS
tts = get_tts_service(API_KEY, URL)

# --- Streamlit UI ---
st.set_page_config(page_title="EchoVerse", layout="wide")
st.title("🎧 EchoVerse - AI Audiobook Generator")

# File or text input
st.subheader("📌 Upload Text or Paste Below")
uploaded_file = st.file_uploader("Upload .txt file", type=["txt"])
text_input = st.text_area("Or paste your text here:", height=200)

# Select tone (dummy simulation here – would use Watsonx Granite LLM in real case)
tone = st.radio("🎭 Choose a tone:", ["Neutral", "Suspenseful", "Inspiring"])

# Select voice
voice = st.selectbox("🗣️ Choose Voice:", 
                     ["en-US_AllisonV3Voice", "en-US_MichaelV3Voice", "en-US_LisaV3Voice"])

# Handle text input
if uploaded_file is not None:
    text_input = uploaded_file.read().decode("utf-8")

if st.button("Generate Audiobook 🎶"):
    if text_input.strip():
        # ✅ (Simulated) Tone adaptation (here just tagging text; replace with Watsonx Granite API call)
        adapted_text = f"[{tone} Version]\n\n{text_input}"

        # Display side-by-side text
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📖 Original Text")
            st.write(text_input)
        with col2:
            st.subheader(f"✨ {tone} Adapted Text")
            st.write(adapted_text)

        # Convert to speech
        audio_path = synthesize_text(tts, adapted_text, voice)

        # Play & Download
        st.audio(audio_path, format="audio/mp3")
        with open(audio_path, "rb") as f:
            st.download_button("⬇️ Download Audio", f, file_name="audiobook.mp3")
    else:
        st.warning("⚠️ Please upload or paste some text.")
