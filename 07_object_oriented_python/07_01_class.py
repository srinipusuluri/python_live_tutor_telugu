"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 27: క్లాస్ (Class)

Class అంటే objects తయారుచేయడానికి వాడే blueprint (నమూనా). ఇది data (attributes), behavior (methods) ను ఒకే design లో కలుపుతుంది, ఆ design ను మళ్ళీ మళ్ళీ వాడుకోవచ్చు. class keyword తో class ను define చేస్తాం.

ఒక ఇంటి plan ఒక్కటే ఉన్నా, దానితో చాలా ఇళ్ళు కట్టవచ్చు. Class కూడా అలాంటిదే.

Run చేయడానికి:  python 07_01_class.py

ఆశించిన output (Expected output):
    AI Academy
    Maya
    16
"""

class Student:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    # ఒక సాదా class definition
    school = "AI Academy"  # ప్రతి student పంచుకునే class attribute
    name = "Maya"  # student కు default పేరు (name)
    age = 16  # student కు default వయస్సు (age)

student1 = Student()  # class నుంచి ఒక object తయారుచేస్తుంది
print(student1.school)  # school ను చూపిస్తుంది
print(student1.name)  # name ను చూపిస్తుంది
print(student1.age)  # age ను చూపిస్తుంది
