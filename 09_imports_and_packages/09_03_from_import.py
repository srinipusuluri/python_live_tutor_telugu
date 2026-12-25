"""Python Zero-to-Practice (తెలుగు) | 09 · ఇంపోర్ట్స్ & ప్యాకేజీలు | పాఠం 42: from … import స్టేట్‌మెంట్

from module import name అని రాస్తే, ఎంచుకున్న function, class లేదా value ప్రస్తుత namespace (ఇప్పుడు వాడుకోగలిగే పేర్లు) లోకి వస్తుంది. తర్వాత దాన్ని module పేరు ముందు పెట్టకుండానే వాడవచ్చు.

ఉదాహరణకు from math import sqrt రాసిన తర్వాత, math.sqrt(49) బదులు నేరుగా sqrt(49) అని రాయవచ్చు.

Run చేయడానికి:  python 09_03_from_import.py

ఆశించిన output (Expected output):
    7.0
    5
"""

from math import sqrt, ceil  # ఈ module నుంచి ఎంచుకున్న పేర్లను మాత్రమే import చేస్తున్నాం
print(sqrt(49))  # ఈ విలువను output లో చూపిస్తుంది
print(ceil(4.2))  # ఈ విలువను output లో చూపిస్తుంది
