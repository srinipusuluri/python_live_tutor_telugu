"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 124: 04. Text ను మాటగా మార్చడం (Text-to-Speech Converter)

రాసిన text ను మాట్లాడే audio గా మార్చి, దాన్ని ఒక MP3 file గా save చేయండి.

Run చేయడానికి:  python A1_04_text_to_speech_converter.py

ఆశించిన output (Expected output):
    Saved: hello.mp3
"""

# pip install gTTS   (internet connection అవసరం)
# gTTS అంటే Google Text-to-Speech
from gtts import gTTS

# గట్టిగా చదవాల్సిన వాక్యం
text = "Hello! Welcome to Python Zero to Practice."
# text ను సాధారణ వేగంతో English మాటలుగా మారుస్తుంది
speech = gTTS(text=text, lang="en", slow=False)
# ఆ శబ్దాన్ని MP3 file గా save చేస్తుంది
speech.save("hello.mp3")                 # ఈ file ను ఏ audio player తోనైనా తెరవండి
print("Saved: hello.mp3")
