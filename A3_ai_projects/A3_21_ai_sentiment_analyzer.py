"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 141: 21. AI భావ విశ్లేషణ (Sentiment Analyzer)

Text positive, negative లేదా neutral గా ఉందో గుర్తించి, దానికి ఒక confidence score (ఎంత నమ్మకం) చూపిస్తుంది. ఈ version ఒక చిన్న scikit-learn model ను train చేస్తుంది; transformers తో చేసే ఇంకో option comments లో ఉంది.

Run చేయడానికి:  python A3_21_ai_sentiment_analyzer.py

ఆశించిన output (Expected output):
    'I love this wonderful product': positive (42%)
    'This is awful and bad': negative (49%)
    'The package arrived': neutral (46%)
"""

# text ను సంఖ్యలుగా మార్చి, వాటి నుంచి నేర్చుకోవడానికి tools
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

# Training వాక్యాలు: 3 positive, 3 negative, 3 neutral
texts = [
    "I love this, it is great", "Amazing and wonderful experience", "Very happy with the result",
    "This is terrible", "I hate it, awful and bad", "Very disappointed and angry",
    "It is okay", "The package arrived on Tuesday", "Average product, nothing special",
]
# సమాధానాలు, వాక్యాల క్రమంలోనే
labels = ["positive"] * 3 + ["negative"] * 3 + ["neutral"] * 3

# ప్రత్యేకంగా కనిపించే పదాలకు TF-IDF ఎక్కువ weight (ప్రాధాన్యం) ఇస్తుంది
model = make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000))
# model ను train చేద్దాం
model.fit(texts, labels)

# కొత్త వాక్యాలతో ప్రయత్నిద్దాం
for sentence in ["I love this wonderful product", "This is awful and bad", "The package arrived"]:
    # ప్రతి label కి ఎంత అవకాశం ఉందో, వాటిలో ఏది ఎక్కువో
    probabilities = model.predict_proba([sentence])[0]
    best = probabilities.argmax()
    print(f"{sentence!r}: {model.classes_[best]} ({probabilities[best]:.0%})")
