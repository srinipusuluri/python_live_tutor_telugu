"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 60: లాంబ్డా ఫంక్షన్లు (Lambda Functions)

lambda అనేది ఒకే line లో రాసే చిన్న, పేరు లేని (anonymous) function: lambda arguments: expression. Sort key లాంటి చిన్న, ఒకసారి వాడి వదిలేసే logic కి ఇది బాగా ఉపయోగపడుతుంది.

Run చేయడానికి:  python 12A_01_lambda_functions.py

ఆశించిన output (Expected output):
    10
    ('bag', 30.0)
"""

double = lambda x: x * 2          # def double(x): return x * 2 కి సమానం
print(double(5))

products = [("pen", 1.5), ("book", 12.0), ("bag", 30.0)]
# ఆచరణలో ఉపయోగం: items ను ఎలా పోల్చాలో sorted() కి చెబుతుంది
by_price = sorted(products, key=lambda p: p[1], reverse=True)
print(by_price[0])
