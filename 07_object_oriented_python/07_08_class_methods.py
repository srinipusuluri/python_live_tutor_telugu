"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 34: క్లాస్ మెథడ్స్ (Class methods)

Class method తన మొదటి argument గా class నే పొందుతుంది. దానికి సంప్రదాయంగా cls అని పేరు పెడతారు. దీని పైన @classmethod decorator పెట్టాలి.

ఇది alternate constructors (object తయారుచేసే ఇంకో పద్ధతి) కోసం, class-level data మీద పనిచేసే behavior కోసం ఉపయోగపడుతుంది.

ఉదాహరణకు school పేరు మారితే అది అందరు students కు ఒకేసారి మారాలి. అందుకే school అనేది class-level data.

Run చేయడానికి:  python 07_08_class_methods.py

ఆశించిన output (Expected output):
    Python Academy
"""

class Student:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    school = "AI Academy"  # school కు ఒక విలువ ఇస్తున్నాం

    @classmethod  # కింద ఉన్న definition కు ఈ decorator ను వర్తింపజేస్తుంది
    def change_school(cls, new_name):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        cls.school = new_name  # cls.school కు ఒక విలువ ఇస్తున్నాం

Student.change_school("Python Academy")  # ఈ పని చేయడానికి ఈ method ను పిలుస్తుంది (call చేస్తుంది)
print(Student.school)  # ఈ విలువను output లో చూపిస్తుంది
