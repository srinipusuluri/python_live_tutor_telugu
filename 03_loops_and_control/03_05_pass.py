"""Python Zero-to-Practice (తెలుగు) | 03 · లూప్స్ & నియంత్రణ | పాఠం 13: pass స్టేట్‌మెంట్

pass ఒక placeholder statement (ఖాళీ స్థానాన్ని నింపే statement). Run అయినప్పుడు ఇది ఏమీ చేయదు.

కానీ code ను plan చేస్తున్నప్పుడు లేదా రాస్తున్నప్పుడు, syntax పరంగా సరైన ఖాళీ block రాయడానికి ఇది సహాయపడుతుంది.

Run చేయడానికి:  python 03_05_pass.py

ఆశించిన output (Expected output):
    0
    1
    2
"""

for number in range(3):  # iterable లోని ప్రతి item కి ఈ block ను repeat చేస్తుంది
    if number == 1:  # condition ను పరీక్షిస్తుంది; నిజమైతే లోపలి (indented) block ను run చేస్తుంది
        pass  # TODO: తర్వాత logic జోడించాలి
    print(number)  # ఈ విలువను output లో చూపిస్తుంది
