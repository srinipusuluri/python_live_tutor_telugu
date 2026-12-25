"""Python Zero-to-Practice (తెలుగు) | 09 · ఇంపోర్ట్స్ & ప్యాకేజీలు | పాఠం 41: import as తో మారుపేరు (alias)

as keyword, import చేసిన module కు లేదా object కు ఒక చిన్న local పేరు (alias, అంటే మారుపేరు) ఇస్తుంది. Data science లో aliases చాలా సాధారణం, ఉదాహరణకు import numpy as np, import pandas as pd.

"Lakshmi Narasimha" ను ఇంట్లో "Lachi" అని పిలిచినట్టే: మనిషి అదే, పిలిచే పేరు మాత్రమే చిన్నది.

Run చేయడానికి:  python 09_02_import_as_alias.py

ఆశించిన output (Expected output):
    120
    9.0
"""

import math as m  # Module ను import చేస్తున్నాం, దాంతో దానిలోని tools వాడుకోవచ్చు
print(m.factorial(5))  # ఈ విలువను output లో చూపిస్తుంది
print(round(m.sqrt(81), 1))  # ఈ విలువను output లో చూపిస్తుంది
