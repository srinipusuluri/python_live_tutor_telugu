"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 135: 15. దగ్గరి పొరుగువారు (K-Nearest Neighbors)

KNN ఒక కొత్త item ను classify చేయడానికి, తన దగ్గర దాచుకున్న examples లో దానికి బాగా పోలి ఉన్న k examples ను చూసి, వాటిలో ఎక్కువ మంది (majority) చెప్పిన సమాధానాన్ని తీసుకుంటుంది.

ఉదాహరణకు, Ravi Vijayawada లో కొత్త ఇంటికి వచ్చి, దగ్గరలో ఉన్న ముగ్గురు పొరుగువారిని మంచి hotel ఏది అని అడిగి, ఎక్కువ మంది చెప్పినదాన్నే ఎంచుకున్నట్టు.

Run చేయడానికి:  python A2_15_k_nearest_neighbors_knn.py

ఆశించిన output (Expected output):
    [155, 8] -> apple
"""

# K-NEAREST NEIGHBORS: దగ్గరగా ఉన్న k examples ను చూసి, majority సమాధానాన్నే తీసుకుంటుంది
# KNN model ను import చేద్దాం
from sklearn.neighbors import KNeighborsClassifier

# [బరువు grams లో, తొక్క నునుపు 0-10]
# ప్రతి పండుకు రెండు కొలతలు, ఒక పేరు ఉంటాయి
fruits = [[150, 9], [170, 8], [160, 9], [130, 3], [120, 2], [140, 3]]
# names[i] అనేది fruits[i] కి label
names = ["apple", "apple", "apple", "orange", "orange", "orange"]

# model ను తయారుచేసి, దానికి examples ఇద్దాం
model = KNeighborsClassifier(n_neighbors=3)         # దగ్గరి 3 neighbors ను అడుగుతుంది
model.fit(fruits, names)                            # KNN కేవలం data ను గుర్తుపెట్టుకుంటుంది

# ఒక కొత్త పండు వివరాలు ఇచ్చి, మళ్ళీ run చేయండి
weight = 155     # INPUT: బరువు (grams)
smoothness = 8   # INPUT: తొక్క నునుపు (0-10)

# n_neighbors=3 అంటే 3 లో majority చెప్పిందే గెలుస్తుంది
new_fruit = [weight, smoothness]
# predict() ఒక list ఇస్తుంది, అందుకే [0] ఆ ఒక్క సమాధానాన్ని తీసుకుంటుంది
print(new_fruit, "->", model.predict([new_fruit])[0])
