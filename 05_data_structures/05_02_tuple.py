"""Python Zero-to-Practice (తెలుగు) | 05 · డేటా స్ట్రక్చర్లు | పాఠం 19: టపుల్ (Tuple)

Tuple అంటే క్రమంగా (ordered) ఉండే, మార్చలేని (immutable) collection.

ఒకసారి తయారుచేసిన తర్వాత మారకూడని, స్థిరమైన విలువల గుంపు కోసం ఇది ఉపయోగపడుతుంది. ఉదాహరణకు ఒక బిందువు యొక్క x, y స్థానాలు (10, 20). Tuples కు సాధారణంగా parentheses ( ) వాడతారు.

Run చేయడానికి:  python 05_02_tuple.py

ఆశించిన output (Expected output):
    (10, 20)
    X: 10
    Length: 2
"""

point = (10, 20)  # point కు ఒక విలువ ఇస్తున్నాం
print(point)  # ఈ విలువను output లో చూపిస్తుంది
print("X:", point[0])  # ఈ విలువను output లో చూపిస్తుంది
print("Length:", len(point))  # ఈ విలువను output లో చూపిస్తుంది
