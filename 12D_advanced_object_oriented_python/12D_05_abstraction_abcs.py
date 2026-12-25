"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 91: అబ్‌స్ట్రాక్షన్ (Abstraction, ABCs)

Abstract base class (ABC), ప్రతి subclass తప్పకుండా రాయాల్సిన (implement చేయాల్సిన) methods ను నిర్ణయిస్తుంది. Abstract class నుంచి నేరుగా object ను తయారు చేయలేరు.

కోడ్‌లో Shape ఒక ఒప్పందం (contract) లాంటిది: 'ప్రతి shape కు area() ఉండాలి'. Rectangle ఆ area() ను నిజంగా రాస్తుంది.

Run చేయడానికి:  python 12D_05_abstraction_abcs.py

ఆశించిన output (Expected output):
    12
    Error: Can't instantiate abstract class Shape without an implementation for abstract method 'area'
"""

from abc import ABC, abstractmethod  # abstract classes కోసం tools

class Shape(ABC):                    # abstract base class: ఒక ఒప్పందం (contract)
    @abstractmethod                  # subclasses దీన్ని తప్పకుండా అందించాలి
    def area(self):                  # method పేరు మాత్రమే, అసలు logic లేదు
        ...                          # ... అనేది ఖాళీ placeholder

class Rectangle(Shape):              # Shape లో ఒక నిజమైన (concrete) రకం
    def __init__(self, w, h):        # width, height తీసుకుంటుంది
        self.w, self.h = w, h        # రెండు విలువలనూ దాచుకుంటుంది
    def area(self):                  # area() ఒప్పందాన్ని నెరవేరుస్తుంది
        return self.w * self.h       # width గుణించు height

print(Rectangle(3, 4).area())        # 3 * 4 = 12

try:                                 # అనుమతి లేని పనిని ప్రయత్నిస్తుంది
    Shape()                          # abstract class: దీని objects తయారు చేయలేం
except TypeError as err:             # Python ఇచ్చే error ను పట్టుకుంటుంది
    print("Error:", err)             # ఎందుకు fail అయిందో చూపిస్తుంది
