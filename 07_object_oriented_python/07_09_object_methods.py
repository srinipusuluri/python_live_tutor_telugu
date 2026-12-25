"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 35: ఆబ్జెక్ట్ మెథడ్స్ (Object methods)

Instance method ను class లోపల define చేస్తాం. అది ప్రస్తుత instance ను self గా పొందుతుంది. ఆ object attributes ను చదవగలదు, update చేయగలదు. ఎక్కువగా వాడే method రకం ఇదే.

ఉదాహరణకు Student("Ravi") object మీద introduce() పిలిస్తే "My name is Ravi" వస్తుంది.

Run చేయడానికి:  python 07_09_object_methods.py

ఆశించిన output (Expected output):
    My name is Maya
"""

class Student:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def __init__(self, name):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        self.name = name  # self.name కు ఒక విలువ ఇస్తున్నాం
    def introduce(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        return f"My name is {self.name}"  # ఈ result ను పిలిచిన చోటికి తిరిగి పంపుతుంది (return)

student = Student("Maya")  # student కు ఒక విలువ ఇస్తున్నాం
print(student.introduce())  # ఈ విలువను output లో చూపిస్తుంది
