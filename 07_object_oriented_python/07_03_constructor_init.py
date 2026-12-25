"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 29: కన్‌స్ట్రక్టర్: __init__

__init__ అనేది initializer method. Python ఒక కొత్త instance ను తయారుచేసిన తర్వాత దీన్ని పిలుస్తుంది (call చేస్తుంది). సాధారణంగా ఇది object attributes కు మొదటి విలువలు (starting values) ఇస్తుంది. దీని మొదటి parameter కు సంప్రదాయంగా self అని పేరు పెడతారు.

ఉదాహరణకు Student("Ravi", 16) అని రాస్తే, __init__ ఆ object లో name, age విలువలను దాచిపెడుతుంది.

Run చేయడానికి:  python 07_03_constructor_init.py

ఆశించిన output (Expected output):
    Maya 16
"""

class Student:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def __init__(self, name, age):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        self.name = name  # name ను ఈ object లో దాచుకుంటుంది
        self.age = age  # self.age కు ఒక విలువ ఇస్తున్నాం

student = Student("Maya", 16)  # student కు ఒక విలువ ఇస్తున్నాం
print(student.name, student.age)  # ఈ విలువను output లో చూపిస్తుంది
