"""Python Zero-to-Practice (తెలుగు) | 06 · స్ట్రింగ్స్ & కలెక్షన్లు | పాఠం 26: లిస్ట్ కాంప్రహెన్షన్ (List comprehension)

List comprehension ఒక iterable (ఉదాహరణకు ఒక list) నుంచి కొత్త list ను ఒకే చిన్న expression లో తయారుచేస్తుంది. అందులో ప్రతి item ను మార్చే పని (transformation), కావాలంటే ఒక షరతు (condition) కూడా ఉండవచ్చు.

• [n * n for n in numbers] ప్రతి సంఖ్య వర్గాన్ని (square) ఇస్తుంది.
• [n for n in numbers if n % 2 == 0] సరి సంఖ్యలను మాత్రమే ఇస్తుంది.

Run చేయడానికి:  python 06_05_list_comprehension.py

ఆశించిన output (Expected output):
    [1, 4, 9, 16, 25]
    [2, 4]
"""

numbers = [1, 2, 3, 4, 5]  # numbers కు ఒక విలువ ఇస్తున్నాం
squares = [n * n for n in numbers]  # squares కు ఒక విలువ ఇస్తున్నాం
evens = [n for n in numbers if n % 2 == 0]  # ఈ ఉదాహరణలో భాగంగా ఈ statement ను run చేస్తుంది
print(squares)  # ఈ విలువను output లో చూపిస్తుంది
print(evens)  # ఈ విలువను output లో చూపిస్తుంది
