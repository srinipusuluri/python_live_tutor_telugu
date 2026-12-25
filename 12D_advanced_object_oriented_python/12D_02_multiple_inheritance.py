"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 88: బహుళ వారసత్వం (Multiple Inheritance)

ఒక class ఒకటి కంటే ఎక్కువ parents నుంచి వారసత్వం పొందవచ్చు. ఏ method వాడాలో Python, Method Resolution Order (MRO) ప్రకారం నిర్ణయిస్తుంది. ఆ వరుసను ClassName.__mro__ లో చూడవచ్చు.

Run చేయడానికి:  python 12D_02_multiple_inheritance.py

ఆశించిన output (Expected output):
    walks
    dives
    ['Duck', 'Walker', 'Swimmer', 'object']
"""

class Walker:                              # మొదటి parent class
    def move(self):                        # move అనే పేరున్న method
        return "walks"                     # move కు Walker ఇచ్చే version

class Swimmer:                             # రెండో parent class
    def move(self):                        # Walker లో ఉన్న method పేరే
        return "swims"                     # move కు Swimmer ఇచ్చే version
    def dive(self):                        # Swimmer లో మాత్రమే ఉన్న method
        return "dives"                     # "dives" అనే text ను తిరిగి ఇస్తుంది

class Duck(Walker, Swimmer):               # ఇద్దరు parents; Walker ముందు ఉంది
    pass                                   # ఇక్కడ కొత్త కోడ్ అవసరం లేదు

d = Duck()                                 # ఒక Duck object ను తయారు చేస్తుంది
print(d.move())                            # Walker గెలుస్తుంది: అది ముందు రాసి ఉంది
print(d.dive())                            # Walker లో లేదు, Swimmer లో దొరికింది
print([c.__name__ for c in Duck.__mro__])  # వెతికే వరుసను (MRO) చూపిస్తుంది
