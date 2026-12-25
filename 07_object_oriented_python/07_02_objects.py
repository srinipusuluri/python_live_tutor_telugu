"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 28: ఆబ్జెక్ట్స్ (Objects)

Object అంటే ఒక class యొక్క instance (ఆ class నుంచి తయారైన ఒకటి). ప్రతి object తన సొంత attribute విలువలను దాచుకోగలదు, తన class లో define చేసిన methods ను వాడగలదు.

ఉదాహరణకు ఒకే Student class నుంచి Ravi, Lakshmi అనే రెండు objects తయారుచేయవచ్చు. ఒక్కొక్కరికి వేరే name, వేరే age ఉంటాయి.

Run చేయడానికి:  python 07_02_objects.py

ఆశించిన output (Expected output):
    Maya 16
    Arun 17
"""

class Student:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    pass  # Placeholder statement; కావాలనే ఏమీ చేయదు

student1 = Student()  # student1 కు ఒక విలువ ఇస్తున్నాం
student2 = Student()  # student2 కు ఒక విలువ ఇస్తున్నాం
student1.name = "Maya"  # student1.name కు ఒక విలువ ఇస్తున్నాం
student2.name = "Arun"  # student2.name కు ఒక విలువ ఇస్తున్నాం
student1.age = 16  # ప్రతి object తన సొంత age ను దాచుకుంటుంది
student2.age = 17
print(student1.name, student1.age)  # name, age ను చూపిస్తుంది
print(student2.name, student2.age)  # name, age ను చూపిస్తుంది
