"""Python Zero-to-Practice (తెలుగు) | 03 · లూప్స్ & నియంత్రణ | పాఠం 11: break స్టేట్‌మెంట్

break, తనను చుట్టుకొని ఉన్న దగ్గరి loop నుండి వెంటనే బయటకు వచ్చేస్తుంది.

Loop సహజంగా పూర్తయ్యే ముందే, ఆపాల్సిన condition వచ్చినప్పుడు దీన్ని వాడండి.

Run చేయడానికి:  python 03_03_break.py

ఆశించిన output (Expected output):
    1
    2
    3
    Loop finished
"""

for number in range(1, 6):  # iterable లోని ప్రతి item కి ఈ block ను repeat చేస్తుంది
    if number == 4:  # condition ను పరీక్షిస్తుంది; నిజమైతే లోపలి (indented) block ను run చేస్తుంది
        break  # 4 కి చేరగానే ఆపేస్తుంది
    print(number)  # ఈ విలువను output లో చూపిస్తుంది
print("Loop finished")  # ఈ విలువను output లో చూపిస్తుంది
