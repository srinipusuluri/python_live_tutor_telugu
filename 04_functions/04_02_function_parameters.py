"""Python Zero-to-Practice (తెలుగు) | 04 · ఫంక్షన్లు | పాఠం 16: ఫంక్షన్ పారామీటర్లు (Function parameters)

Parameters అంటే function definition లో రాసే పేర్లు. Arguments అంటే function ను call చేసేటప్పుడు ఇచ్చే అసలు విలువలు.

Parameters వల్ల ఒకే function వేర్వేరు inputs తో పనిచేయగలదు. ఉదాహరణకు greet("Ravi"), greet("Lakshmi") రెండూ ఒకే function తో వేర్వేరు పేర్లను పలకరిస్తాయి.

Run చేయడానికి:  python 04_02_function_parameters.py

ఆశించిన output (Expected output):
    Hello, Maya!
    Welcome, Arun!
"""

def greet(name, greeting="Hello"):  # మళ్ళీ వాడుకోగల ఒక function లేదా method ను define చేస్తుంది
    print(f"{greeting}, {name}!")  # ఈ విలువను output లో చూపిస్తుంది

greet("Maya")  # ఉదాహరణలో భాగంగా ఈ statement ను run చేస్తుంది
greet("Arun", greeting="Welcome")  # greeting ను keyword argument గా ఇచ్చి greet() ను call చేస్తున్నాం
