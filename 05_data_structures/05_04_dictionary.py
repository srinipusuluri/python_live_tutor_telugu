"""Python Zero-to-Practice (తెలుగు) | 05 · డేటా స్ట్రక్చర్లు | పాఠం 21: డిక్షనరీ (Dictionary)

Dictionary, key-value జతలను దాచుకుంటుంది. Keys ప్రత్యేకంగా (unique) ఉంటాయి, వాటితో values ను వెతుకుతాం.

Dictionaries ను మార్చవచ్చు (mutable). Structured records కోసం వీటిని ఎక్కువగా వాడతారు. ఉదాహరణకు ఒక విద్యార్థి వివరాలు: {"name": "Lakshmi", "city": "Vijayawada"}.

Run చేయడానికి:  python 05_04_dictionary.py

ఆశించిన output (Expected output):
    Maya
    Not provided
    {'name': 'Maya', 'age': 16, 'grade': 'A'}
"""

student = {"name": "Maya", "age": 16}  # student కు ఒక విలువ ఇస్తున్నాం
student["grade"] = "A"  # student["grade"] కు ఒక విలువ ఇస్తున్నాం
print(student["name"])  # ఈ విలువను output లో చూపిస్తుంది
print(student.get("city", "Not provided"))  # ఈ విలువను output లో చూపిస్తుంది
print(student)  # ఈ విలువను output లో చూపిస్తుంది
