"""Python Zero-to-Practice (తెలుగు) | 06 · స్ట్రింగ్స్ & కలెక్షన్లు | పాఠం 24: స్ట్రింగ్ స్లైసింగ్ (String slicing)

Slicing ఒక sequence నుంచి ఒక భాగాన్ని [start:stop:step] తో బయటకు తీస్తుంది.
• start దగ్గర ఉన్న అక్షరం result లో ఉంటుంది.
• stop దగ్గర ఉన్న అక్షరం result లో ఉండదు.
• Negative indexes చివరి నుంచి లెక్కిస్తాయి (-1 అంటే చివరి అక్షరం).

ఉదాహరణకు "Vijayawada"[0:6] అంటే "Vijaya".

Run చేయడానికి:  python 06_03_string_slicing.py

ఆశించిన output (Expected output):
    PYT
    THON
    HON
    NOHTYP
"""

word = "PYTHON"  # word కు ఒక విలువ ఇస్తున్నాం
print(word[0:3])  # ఈ విలువను output లో చూపిస్తుంది
print(word[2:])  # ఈ విలువను output లో చూపిస్తుంది
print(word[-3:])  # ఈ విలువను output లో చూపిస్తుంది
print(word[::-1])  # ఈ విలువను output లో చూపిస్తుంది
