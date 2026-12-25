"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 137: 17. నైవ్ బేయిస్ (Naive Bayes)

Naive Bayes, text ను classify చేయడానికి ప్రతి class లో పదాలు (words) వచ్చే probabilities ను వాడుతుంది. ఇది వేగంగా పనిచేస్తుంది, తక్కువ data ఉన్నా బాగా పనిచేస్తుంది.

Run చేయడానికి:  python A2_17_naive_bayes.py

ఆశించిన output (Expected output):
    'great story loved it' -> positive
    'boring and terrible' -> negative
"""

# NAIVE BAYES: పదాల లెక్కలు, probabilities సహాయంతో text ను classify చేస్తుంది
# ఒక tool పదాలను లెక్కిస్తుంది, ఇంకొకటి ఆ లెక్కల నుంచి నేర్చుకుంటుంది
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# మూడు positive reviews, తర్వాత మూడు negative reviews
reviews = ["great movie loved it", "wonderful acting and great story",
           "loved the happy ending", "boring movie hated it",
           "terrible acting and weak story", "hated the slow ending"]
labels = ["positive"] * 3 + ["negative"] * 3

# reviews ను సంఖ్యలుగా మారుద్దాం
vectorizer = CountVectorizer()                      # text ను పదాల లెక్కలుగా మారుస్తుంది
# fit_transform పదజాలం (vocabulary) నేర్చుకుని, ప్రతి పదాన్ని లెక్కిస్తుంది
X = vectorizer.fit_transform(reviews)

# ఆ సంఖ్యల మీద train చేద్దాం
model = MultinomialNB()                             # ప్రతి class లో పదాలు ఎంత తరచుగా వస్తాయో నేర్చుకుంటుంది
# ఏ label లో ఏ పదాలు సాధారణంగా వస్తాయో నేర్చుకుంటుంది
model.fit(X, labels)

# కొత్త reviews లో కూడా అదే విధంగా పదాలను లెక్కించి, తర్వాత predict చేద్దాం
review_1 = "great story loved it"   # INPUT: మొదటి review
review_2 = "boring and terrible"    # INPUT: రెండో review
new_reviews = [review_1, review_2]
# fit కాకుండా transform వాడండి, అప్పుడు కొత్త text కూడా అదే vocabulary వాడుతుంది
for text, label in zip(new_reviews, model.predict(vectorizer.transform(new_reviews))):
    print(f"'{text}' -> {label}")
