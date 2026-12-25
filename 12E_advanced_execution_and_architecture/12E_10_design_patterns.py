"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 106: డిజైన్ ప్యాటర్న్స్ (Design Patterns)

Design patterns అంటే తరచుగా వచ్చే design సమస్యలకు ఇప్పటికే నిరూపితమైన పరిష్కారాలు. Factory, objects ను ఎలా తయారుచేస్తుందో (creation logic) బయటకు చూపించకుండా objects ను తయారుచేస్తుంది. Singleton ఒకే ఒక instance మాత్రమే ఉండేలా చూస్తుంది.

Run చేయడానికి:  python 12E_10_design_patterns.py

ఆశించిన output (Expected output):
    Meow
    True True
"""

class Dog:
    def speak(self): return "Woof"
class Cat:
    def speak(self): return "Meow"

def animal_factory(kind):                    # Factory ప్యాటర్న్
    animals = {"dog": Dog, "cat": Cat}
    return animals[kind]()

print(animal_factory("cat").speak())

class Settings:                              # Singleton ప్యాటర్న్
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.debug = False
        return cls._instance

a, b = Settings(), Settings()
a.debug = True
print(b.debug, a is b)
