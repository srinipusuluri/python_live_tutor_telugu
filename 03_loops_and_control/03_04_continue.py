"""Python Zero-to-Practice (తెలుగు) | 03 · లూప్స్ & నియంత్రణ | పాఠం 12: continue స్టేట్‌మెంట్

continue, ప్రస్తుత iteration లో మిగిలిన statements ను skip చేసి, loop యొక్క తర్వాతి iteration కి వెళ్తుంది.

Run చేయడానికి:  python 03_04_continue.py

ఆశించిన output (Expected output):
    1
    2
    4
    5
"""

for number in range(1, 6):  # iterable లోని ప్రతి item కి ఈ block ను repeat చేస్తుంది
    if number == 3:  # condition ను పరీక్షిస్తుంది; నిజమైతే లోపలి (indented) block ను run చేస్తుంది
        continue  # 3 ని skip చేస్తుంది
    print(number)  # ఈ విలువను output లో చూపిస్తుంది
