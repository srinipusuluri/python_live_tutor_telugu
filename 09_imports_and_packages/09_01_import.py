"""Python Zero-to-Practice (తెలుగు) | 09 · ఇంపోర్ట్స్ & ప్యాకేజీలు | పాఠం 40: import స్టేట్‌మెంట్

import ఒక module ను load చేస్తుంది, దాంతో దానిలోని functions, classes, values ను మీరు వాడుకోవచ్చు. Module అంటే సాధారణంగా ఒక Python file. ఒక member ను వాడేటప్పుడు దాని ముందు module పేరు రాయండి, ఉదాహరణకు math.sqrt().

ఒక పనిముట్ల పెట్టె (toolbox) తెచ్చుకున్నట్టు అనుకోండి: import math అంటే math అనే పెట్టెను తెచ్చుకోవడం, math.sqrt() అంటే ఆ పెట్టెలోని sqrt అనే పనిముట్టును వాడటం.

Run చేయడానికి:  python 09_01_import.py

ఆశించిన output (Expected output):
    5.0
    3.141592653589793
"""

import math  # Module ను import చేస్తున్నాం, దాంతో దానిలోని tools వాడుకోవచ్చు
print(math.sqrt(25))  # ఈ విలువను output లో చూపిస్తుంది
print(math.pi)  # ఈ విలువను output లో చూపిస్తుంది
