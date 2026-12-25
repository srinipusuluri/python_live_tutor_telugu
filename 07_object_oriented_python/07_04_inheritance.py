"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 30: వారసత్వం (Inheritance)

Inheritance (వారసత్వం) వల్ల ఒక child class, parent class ను మళ్ళీ వాడుకోవచ్చు, ఇంకా విస్తరించవచ్చు. Child class:
• వారసత్వంగా వచ్చిన attributes, methods ను వాడవచ్చు,
• కొత్త behavior జోడించవచ్చు,
• లేదా ఒక method ను override చేయవచ్చు (దాని సొంత version రాయవచ్చు).

పిల్లలకు తల్లిదండ్రుల నుంచి కొన్ని లక్షణాలు వచ్చినట్టే, ఈ ఉదాహరణలో Dog class కు Animal class నుంచి speak() method వస్తుంది.

Run చేయడానికి:  python 07_04_inheritance.py

ఆశించిన output (Expected output):
    Some sound
    Woof!
"""

class Animal:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def speak(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        print("Some sound")  # ఈ విలువను output లో చూపిస్తుంది

class Dog(Animal):  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def bark(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        print("Woof!")  # ఈ విలువను output లో చూపిస్తుంది

dog = Dog()  # dog కు ఒక విలువ ఇస్తున్నాం
dog.speak()  # ఈ పని చేయడానికి ఈ method ను పిలుస్తుంది (call చేస్తుంది)
dog.bark()  # ఈ పని చేయడానికి ఈ method ను పిలుస్తుంది (call చేస్తుంది)
