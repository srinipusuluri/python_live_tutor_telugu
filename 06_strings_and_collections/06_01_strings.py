"""Python Zero-to-Practice (తెలుగు) | 06 · స్ట్రింగ్స్ & కలెక్షన్లు | పాఠం 22: స్ట్రింగ్స్ (Strings)

String అంటే అక్షరాల (characters) వరుస (sequence). ఒకసారి తయారుచేశాక దాన్ని మార్చలేము, అందుకే దీన్ని immutable అంటారు. Single, double లేదా triple quotes తో string తయారుచేయవచ్చు.

Strings తో indexing, slicing, searching (వెతకడం), joining (కలపడం) చేయవచ్చు. ఇంకా చాలా ఉపయోగకరమైన methods కూడా ఉన్నాయి.

ఉదాహరణకు "Hyderabad" ఒక string. దాని మొదటి అక్షరం "H".

Run చేయడానికి:  python 06_01_strings.py

ఆశించిన output (Expected output):
    Python Basics
    13
    PYTHON BASICS
    python basics
"""

message = "Python Basics"  # message కు ఒక విలువ ఇస్తున్నాం
print(message)  # ఈ విలువను output లో చూపిస్తుంది
print(len(message))  # ఈ విలువను output లో చూపిస్తుంది
print(message.upper())  # ఈ విలువను output లో చూపిస్తుంది
print(message.lower())  # ఈ విలువను output లో చూపిస్తుంది
