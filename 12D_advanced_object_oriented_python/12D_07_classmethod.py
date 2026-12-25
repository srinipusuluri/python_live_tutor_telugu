"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 93: @classmethod డెకరేటర్

Class method కు మొదటి argument గా class (cls) వస్తుంది. వేర్వేరు input formats నుంచి objects తయారు చేసే ప్రత్యామ్నాయ constructors (alternative constructors) కోసం దీన్ని ఎక్కువగా వాడతారు.

ఉదాహరణకు, "Ravi, 16" లాంటి text నుంచి గానీ, పుట్టిన సంవత్సరం నుంచి గానీ ఒక Person object తయారు చేయవచ్చు.

Run చేయడానికి:  python 12D_07_classmethod.py

ఆశించిన output (Expected output):
    Maya 16
    Leo 16
"""

class Person:                               # రెండు అదనపు constructors ఉన్న class
    def __init__(self, name, age):          # సాధారణ constructor
        self.name, self.age = name, age     # రెండు విలువలనూ ఒకేసారి దాచుకుంటుంది

    @classmethod                            # object కాదు, class వస్తుంది
    def from_string(cls, text):             # "name, age" నుంచి Person ను తయారు చేస్తుంది
        name, age = text.split(",")         # comma దగ్గర text ను విడగొడుతుంది
        return cls(name.strip(), int(age))  # శుభ్రం చేసి, మార్చి, తర్వాత తయారు చేస్తుంది

    @classmethod                            # రెండో class method
    def from_birth_year(cls, name, year, current=2026):  # పుట్టిన సంవత్సరం నుంచి Person ను తయారు చేస్తుంది
        return cls(name, current - year)    # age = ప్రస్తుత సంవత్సరం - పుట్టిన సంవత్సరం

p1 = Person.from_string("Maya, 16")         # string నుంచి తయారు చేస్తుంది
p2 = Person.from_birth_year("Leo", 2010)    # పుట్టిన సంవత్సరం నుంచి తయారు చేస్తుంది
print(p1.name, p1.age)                      # Maya 16 అని print చేస్తుంది
print(p2.name, p2.age)                      # Leo 16 అని print చేస్తుంది
