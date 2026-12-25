"""Python Zero-to-Practice (తెలుగు) | 09 · ఇంపోర్ట్స్ & ప్యాకేజీలు | పాఠం 44: import * (అన్నీ ఒకేసారి import)

from module import * అని రాస్తే, ఆ module star import కోసం బయటకు ఇచ్చిన పేర్లన్నీ import అవుతాయి. దీనివల్ల కోడ్ చిన్నదవుతుంది, కానీ ఇప్పటికే ఉన్న పేర్లను ఇది overwrite చేయవచ్చు, ఒక పేరు ఎక్కడి నుంచి వచ్చిందో అర్థం కాకుండా చేయవచ్చు.

అందుకే ఈ పాఠం కోడ్ import * బదులు మంచిదని సూచించే explicit పద్ధతిని (from math import pi, sqrt) చూపిస్తుంది.

Run చేయడానికి:  python 09_05_import.py

ఆశించిన output (Expected output):
    3.14
    4.0
"""

# మంచిదని సూచించే explicit style ఉదాహరణ:
from math import pi, sqrt  # ఈ module నుంచి ఎంచుకున్న పేర్లను మాత్రమే import చేస్తున్నాం
print(round(pi, 2))  # ఈ విలువను output లో చూపిస్తుంది
print(sqrt(16))  # ఈ విలువను output లో చూపిస్తుంది
