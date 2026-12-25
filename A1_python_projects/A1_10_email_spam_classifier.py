"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 130: 10. Email Spam గుర్తింపు (Email Spam Classifier)

Label చేసిన ఉదాహరణల నుంచి నేర్చుకునే Naive Bayes model తో messages ను spam లేదా సరైన (legitimate) message గా వర్గీకరించండి (classify).

Run చేయడానికి:  python A1_10_email_spam_classifier.py

ఆశించిన output (Expected output):
    'Win free cash now' -> Spam
    'Can we meet for lunch tomorrow' -> Not Spam
"""

# మాటలను లెక్కించడానికి, ఆ లెక్కల నుంచి నేర్చుకోవడానికి tools
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

# Training ఉదాహరణలు: మొదటి 6 spam, చివరి 6 సాధారణమైనవి
messages = [
    "Win a free prize now", "Claim your free reward today", "Urgent: you won cash, click here",
    "Cheap loans approved instantly", "Free entry, win money now", "Limited offer, buy now",
    "Meeting moved to 3 pm", "Can you review my report", "Lunch tomorrow with the team",
    "Here are the notes from class", "Please send the project files", "Happy birthday, see you soon",
]
# ప్రతి message కు ఒక సమాధానం (ham అంటే spam కాదు)
labels = ["spam"] * 6 + ["ham"] * 6

# రెండు steps ను కలుపుతుంది: ముందు మాటలు లెక్కించడం, తర్వాత classify చేయడం
model = make_pipeline(CountVectorizer(), MultinomialNB())
# ఉదాహరణల మీద train చేస్తుంది
model.fit(messages, labels)

# రెండు కొత్త messages తో test చేస్తుంది
for text in ["Win free cash now", "Can we meet for lunch tomorrow"]:
    result = model.predict([text])[0]
    print(f"{text!r} -> {'Spam' if result == 'spam' else 'Not Spam'}")
