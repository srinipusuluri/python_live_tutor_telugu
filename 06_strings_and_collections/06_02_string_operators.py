"""Python Zero-to-Practice (తెలుగు) | 06 · స్ట్రింగ్స్ & కలెక్షన్లు | పాఠం 23: స్ట్రింగ్ ఆపరేటర్లు (String operators)

Operators strings తో కూడా పనిచేస్తాయి.
• + strings ను ఒకదాని తర్వాత ఒకటి కలుపుతుంది (concatenation).
• * ఒక string ను ఇచ్చినన్ని సార్లు repeat చేస్తుంది.
• in ఒక string లోపల ఇంకో text ఉందో లేదో చూస్తుంది (membership).
• == రెండు string విలువలు సమానమా అని పోలుస్తుంది.

ఉదాహరణకు "Ravi" + " " + "Kumar" అంటే "Ravi Kumar".

Run చేయడానికి:  python 06_02_string_operators.py

ఆశించిన output (Expected output):
    Python Class
    HaHaHa
    True
    True
"""

first = "Python"  # first కు ఒక విలువ ఇస్తున్నాం
second = "Class"  # second కు ఒక విలువ ఇస్తున్నాం
print(first + " " + second)  # ఈ విలువను output లో చూపిస్తుంది
print("Ha" * 3)  # ఈ విలువను output లో చూపిస్తుంది
print("Py" in first)  # ఈ విలువను output లో చూపిస్తుంది
print(first == "Python")  # ఈ విలువను output లో చూపిస్తుంది
