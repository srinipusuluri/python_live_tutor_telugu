"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 86: zip() ఫంక్షన్

zip() చాలా iterables లోని items ను ఒకే position ప్రకారం జంటలుగా కలుపుతుంది. వాటిలో అన్నింటికంటే చిన్నది అయిపోగానే ఆగిపోతుంది.

ఉదాహరణకు, విద్యార్థుల పేర్ల list, వాళ్ళ marks list ఉంటే, zip() ప్రతి పేరును దాని marks తో జత చేస్తుంది.

Run చేయడానికి:  python 12C_10_zip.py

ఆశించిన output (Expected output):
    Ana 91
    Bo 78
    Cy 85
    {'Ana': 91, 'Bo': 78, 'Cy': 85}
    ('a', 'b') (1, 2)
"""

names = ["Ana", "Bo", "Cy"]
scores = [91, 78, 85]

for name, score in zip(names, scores):
    print(name, score)

print(dict(zip(names, scores)))

pairs = [("a", 1), ("b", 2)]
letters, numbers = zip(*pairs)      # విడదీస్తుంది (unzip)
print(letters, numbers)
