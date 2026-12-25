"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 62: filter() ఫంక్షన్

function ఏ items కి True return చేస్తుందో, ఆ items ను మాత్రమే filter(function, iterable) ఉంచుతుంది. ఫలితం ఒక lazy iterator (అడిగినప్పుడే విలువలు ఇస్తుంది).

ఉదాహరణకు, తరగతిలో 50 లేదా అంతకంటే ఎక్కువ మార్కులు వచ్చిన వారిని మాత్రమే ఎంచుకోవడం.

Run చేయడానికి:  python 12A_03_filter_function.py

ఆశించిన output (Expected output):
    [82, 67, 91]
    ['Ana', 'Bob', 'Cy']
"""

scores = [45, 82, 67, 30, 91]
passed = list(filter(lambda s: s >= 50, scores))
print(passed)

raw = ["Ana", "", "Bob", None, "Cy"]
print(list(filter(None, raw)))  # ఖాళీ / లేని (missing) విలువలను తీసేస్తుంది
