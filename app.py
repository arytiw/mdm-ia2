"""Voice-first multilingual agri assistant - Streamlit mini app.
Run:  streamlit run app.py
Optional: ANTHROPIC_API_KEY (grounded LLM answers), faster-whisper (speech-to-text), gTTS (spoken replies).
"""
import io
import os
import tempfile

import streamlit as st

from core import answer_query, LANGS

st.set_page_config(page_title="Kisan Voice Assistant", page_icon="🌾", layout="wide")

EXAMPLES = {
    "en": ["Why are my cotton leaves turning yellow?", "What is onion price in Pune mandi?", "What is PM Kisan scheme?",
           "Weather in Nagpur today", "How much pesticide dose for cotton?"],
    "hi": ["मेरी कपास की पत्तियां पीली पड़ रही हैं", "पुणे मंडी में कांदा भाव", "पीएम किसान योजना के बारे में बताओ", "सोयाबीन की बुवाई कब करें"],
    "mr": ["माझ्या कापसाची पाने पिवळी पडत आहेत", "कापसाचा भाव अकोला", "कांदा साठवण कशी करावी"],
}
GTTS_CODE = {"en": "en", "hi": "hi", "mr": "mr"}


@st.cache_resource(show_spinner=False)
def load_whisper():
    try:
        from faster_whisper import WhisperModel
        return WhisperModel("small", compute_type="int8")
    except Exception:
        return None


def transcribe(audio_bytes, lang):
    """Speech-to-text with confidence (Module 2). Returns (text, confidence) or (None, 0)."""
    model = load_whisper()
    if model is None:
        return None, 0.0
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        f.write(audio_bytes)
        path = f.name
    try:
        import math
        segs, info = model.transcribe(path, language=lang, vad_filter=True)
        segs = list(segs)
        text = " ".join(s.text.strip() for s in segs).strip()
        conf = sum(math.exp(s.avg_logprob) for s in segs) / len(segs) if segs else 0.0
        return text, conf
    finally:
        os.unlink(path)


def speak(text, lang):
    """Text-to-speech (Module 11). Needs gTTS + internet; silently skipped if unavailable."""
    try:
        from gtts import gTTS
        buf = io.BytesIO()
        gTTS(text=text, lang=GTTS_CODE[lang]).write_to_fp(buf)
        return buf.getvalue()
    except Exception:
        return None


st.title("🌾 Kisan Voice Assistant")
st.caption("Voice-first, multilingual, source-cited farming help. It refuses to guess. Demo knowledge base is sample data.")

with st.sidebar:
    lang = st.selectbox("Language / भाषा / भाषा", list(LANGS), format_func=lambda k: LANGS[k], index=1)
    use_llm = st.toggle("Use Claude for answer wording", value=bool(os.environ.get("ANTHROPIC_API_KEY")),
                        disabled=not os.environ.get("ANTHROPIC_API_KEY"),
                        help="Needs ANTHROPIC_API_KEY. Otherwise answers are extracted from the approved source text.")
    st.markdown("**Try:**")
    for ex in EXAMPLES[lang]:
        if st.button(ex, use_container_width=True):
            st.session_state["q"] = ex

question = st.session_state.get("q", "")
text_in = st.text_input("Ask your question (type, or record below)", value=question)
asr_conf = 1.0

audio = st.audio_input("🎤 Or record a voice note") if hasattr(st, "audio_input") else None
if audio is not None:
    with st.spinner("Transcribing..."):
        t, c = transcribe(audio.getvalue(), lang)
    if t is None:
        st.warning("Speech-to-text model not installed (pip install faster-whisper). Please type your question.")
    else:
        text_in, asr_conf = t, c
        st.info(f"Heard: {t}  (ASR confidence {c:.2f})")

if st.button("Ask", type="primary") or text_in:
    if text_in.strip():
        res = answer_query(text_in, lang, asr_conf=asr_conf, use_llm=use_llm)
        col1, col2 = st.columns([3, 2])
        with col1:
            icon = {"answer": "✅", "refuse": "🛑", "ask_repeat": "🔁"}[res["decision"]]
            st.subheader(f"{icon} Answer")
            st.write(res["answer"])
            if res["sources"]:
                st.markdown("**Sources:** " + "; ".join(res["sources"]))
            audio_out = speak(res["answer"], res["lang"])
            if audio_out:
                st.audio(audio_out, format="audio/mp3")
            else:
                st.caption("Voice reply unavailable (install gTTS and connect to the internet).")
            st.caption("Informational guidance only. Not a substitute for a certified agronomist.")
        with col2:
            st.subheader("Pipeline trace")
            st.metric("Decision", res["decision"].upper(), help=res["reason"])
            st.metric("Confidence", res["confidence"])
            st.json({"reason": res["reason"], **res["trace"]}, expanded=False)
