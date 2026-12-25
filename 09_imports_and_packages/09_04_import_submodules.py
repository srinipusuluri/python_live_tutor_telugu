"""Python Zero-to-Practice (తెలుగు) | 09 · ఇంపోర్ట్స్ & ప్యాకేజీలు | పాఠం 43: సబ్‌మాడ్యూల్స్ (Import submodules)

Packages సంబంధం ఉన్న modules ను folders లోపల folders (directory hierarchy) రూపంలో ఒక క్రమంలో ఉంచుతాయి. మీరు ఒక submodule ను import చేయవచ్చు, ఉదాహరణకు from pathlib import Path లేదా import xml.etree.ElementTree.

ఇంటి చిరునామా లాగా అనుకోండి: xml.etree.ElementTree అంటే xml లోపల etree, దాని లోపల ElementTree.

Run చేయడానికి:  python 09_04_import_submodules.py

ఆశించిన output (Expected output):
    2026
    .txt
"""

from datetime import date  # ఈ module నుంచి ఎంచుకున్న పేర్లను మాత్రమే import చేస్తున్నాం
from pathlib import Path  # ఈ module నుంచి ఎంచుకున్న పేర్లను మాత్రమే import చేస్తున్నాం
print(date(2026, 12, 9).year)  # ఈ విలువను output లో చూపిస్తుంది
print(Path("notes.txt").suffix)  # ఈ విలువను output లో చూపిస్తుంది
