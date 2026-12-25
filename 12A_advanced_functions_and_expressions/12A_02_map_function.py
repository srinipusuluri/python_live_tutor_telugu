"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 61: map() ఫంక్షన్

map(function, iterable) ప్రతి item మీద ఒక function ను apply చేసి, ఒక lazy iterator ను (అడిగినప్పుడే విలువలు ఇచ్చేది) return చేస్తుంది. ఫలితాలు చూడాలంటే దాన్ని list() లో పెట్టండి.

Run చేయడానికి:  python 12A_02_map_function.py

ఆశించిన output (Expected output):
    [10.8, 21.6, 32.4]
    ['Ana', 'Bob']
"""

prices = [10, 20, 30]
with_tax = list(map(lambda p: round(p * 1.08, 2), prices))  # 8% tax కలుపుతుంది
print(with_tax)

names = ["ana", "bob"]
print(list(map(str.title, names)))  # ఇప్పటికే ఉన్న function ను నేరుగా వాడుతుంది
