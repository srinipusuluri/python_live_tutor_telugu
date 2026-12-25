"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 31: పాలిమార్ఫిజం (Polymorphism)

Polymorphism అంటే వేర్వేరు రకాల objects ఒకే method call కు తమ సొంత పద్ధతిలో స్పందించగలగడం. Python లో ఇది తరచుగా method overriding, duck typing ద్వారా జరుగుతుంది.

ఉదాహరణకు "మాట్లాడు" అని చెబితే పిల్లి Meow అంటుంది, కుక్క Woof అంటుంది. ఈ కోడ్ లో కూడా అదే speak() call, కానీ వేర్వేరు ఫలితాలు.

Run చేయడానికి:  python 07_05_polymorphism.py

ఆశించిన output (Expected output):
    Meow
    Woof
"""

class Cat:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def speak(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        return "Meow"  # ఈ result ను పిలిచిన చోటికి తిరిగి పంపుతుంది (return)

class Dog:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def speak(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        return "Woof"  # ఈ result ను పిలిచిన చోటికి తిరిగి పంపుతుంది (return)

for animal in [Cat(), Dog()]:  # iterable లోని ప్రతి item కోసం ఈ block ను మళ్ళీ run చేస్తుంది
    print(animal.speak())  # ఈ విలువను output లో చూపిస్తుంది
