"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 145: 25. AI డాక్యుమెంట్ సారాంశం (AI Document Summarizer)

పొడవైన text documents ను చిన్నగా, సులభంగా చదవగలిగే సారాంశం (summary) గా మారుస్తుంది. పొడవైన text ను model handle చేయగలిగే చిన్న ముక్కలు (chunks) గా విడగొడతారు, తర్వాత ప్రతి chunk కు summary తయారుచేస్తారు.

ఉదాహరణ: రవి దగ్గర 20 పేజీల report ఉంది అనుకోండి. మొత్తం ఒకేసారి model కు ఇవ్వలేం, అందుకే ముక్కలుగా చేసి ఒక్కొక్క దానికి summary తీసుకుంటాం.

Run చేయడానికి:  python A3_25_ai_document_summarizer.py

ఆశించిన output (Expected output):
    Example output:
    Python is a popular language for beginners and experts. It is used in web development, data science and AI.
"""

# pip install transformers torch
# transformers ముందే train చేసిన summarizing model ను ఇస్తుంది
from transformers import pipeline

# model ను load చేస్తుంది
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")

# పొడవైన text model కు చాలా పెద్దది, అందుకే దాన్ని ముక్కలుగా విడగొడతాం
def chunk_words(text, size=400):
    words = text.split()
    for start in range(0, len(words), size):
        # yield ఒకసారికి ఒక ముక్కను తిరిగి ఇస్తుంది
        yield " ".join(words[start:start + size])

# file నుంచి article ను చదువుతుంది
with open("article.txt", encoding="utf-8") as file:
    text = file.read()

# ప్రతి ముక్కకు summary తయారుచేసి, results ను దాచుకుంటుంది
parts = []
for chunk in chunk_words(text):
    summary = summarizer(chunk, max_length=80, min_length=25, do_sample=False)
    parts.append(summary[0]["summary_text"])

# చిన్న summaries అన్నింటినీ కలిపి చూపిస్తుంది
print("\n".join(parts))
