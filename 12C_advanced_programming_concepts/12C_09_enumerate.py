"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 85: enumerate() ఫంక్షన్

Loop చేస్తున్నప్పుడు enumerate() ఒక counter (లెక్క సంఖ్య) ను, item ను కలిపి ఇస్తుంది. కాబట్టి index variable ను మీరే చూసుకోవాల్సిన అవసరం ఉండదు.

Run చేయడానికి:  python 12C_09_enumerate.py

ఆశించిన output (Expected output):
    1. Write code
    2. Test code
    3. Deploy
    Best score at index 1
"""

tasks = ["Write code", "Test code", "Deploy"]
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")

scores = [70, 95, 82]
best_index = max(enumerate(scores), key=lambda pair: pair[1])[0]
print("Best score at index", best_index)
