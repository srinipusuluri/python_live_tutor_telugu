"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 83: అన్‌ప్యాకింగ్ (Unpacking)

Unpacking అంటే ఒక sequence లోని items ను ఒకేసారి చాలా పేర్లకు (variables కు) ఇవ్వడం. ముందు star (*) ఉన్న పేరు మిగిలిపోయిన items ను సేకరిస్తుంది. ** dictionaries ను కలుపుతుంది (merge).

Run చేయడానికి:  python 12C_07_unpacking.py

ఆశించిన output (Expected output):
    1 [2, 3, 4]
    P ['Y', 'T', 'H', 'O'] N
    2 1
    {'theme': 'light', 'size': 16}
    Dallas 32.78 -96.8
"""

a, *b = [1, 2, 3, 4]
print(a, b)

first, *middle, last = "PYTHON"
print(first, middle, last)

x, y = 1, 2
x, y = y, x                  # temp variable లేకుండానే రెండు విలువలను మార్చుకుంటుంది (swap)
print(x, y)

defaults = {"theme": "light", "size": 12}
custom = {"size": 16}
print({**defaults, **custom})      # dicts ను కలుపుతుంది; తర్వాత వచ్చిన విలువే నిలుస్తుంది

name, (lat, lon) = "Dallas", (32.78, -96.8)
print(name, lat, lon)
