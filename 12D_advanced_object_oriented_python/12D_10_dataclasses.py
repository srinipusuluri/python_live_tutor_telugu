"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 96: డేటాక్లాసెస్ (Dataclasses)

సాధారణ annotated fields (type తో రాసిన fields) నుంచి @dataclass మీ కోసం __init__, __repr__, __eq__ లను తనే రాస్తుంది. ముఖ్యంగా data ను దాచుకోవడానికే ఉండే classes కు ఇది బాగా సరిపోతుంది.

Run చేయడానికి:  python 12D_10_dataclasses.py

ఆశించిన output (Expected output):
    Student(name='Maya', grade=10, courses=['Python'])
    True
    {'name': 'Maya', 'grade': 10, 'courses': ['Python']}
    FrozenInstanceError
"""

from dataclasses import dataclass, field, asdict  # data classes కోసం tools

@dataclass                                   # __init__, __repr__, __eq__ లను తనే రాస్తుంది
class Student:                               # ముఖ్యంగా data ను దాచుకునే class
    name: str                                # తప్పనిసరి field: text
    grade: int = 10                          # పూర్ణ సంఖ్య, default గా 10
    courses: list = field(default_factory=list)  # ప్రతి student కు ఒక కొత్త ఖాళీ list

s = Student("Maya")                          # name మాత్రమే తప్పనిసరి
s.courses.append("Python")                   # ఈ student list లో జోడిస్తుంది
print(s)                                     # తయారైన __repr__ ను వాడుతుంది
print(s == Student("Maya", 10, ["Python"]))  # తయారైన __eq__ ను వాడుతుంది: True
print(asdict(s))                             # dictionary గా మారుస్తుంది

@dataclass(frozen=True)                      # frozen అంటే read-only (చదవడానికి మాత్రమే)
class Point:                                 # ఒక సాధారణ point
    x: int                                   # x coordinate విలువ
    y: int                                   # y coordinate విలువ

p = Point(1, 2)                              # (1, 2) point ను తయారు చేస్తుంది
try:                                         # దాన్ని మార్చడానికి ప్రయత్నిస్తుంది
    p.x = 5                                  # frozen object మీద ఇది అనుమతించబడదు
except Exception as err:                     # error ను పట్టుకుంటుంది
    print(type(err).__name__)                # FrozenInstanceError ను print చేస్తుంది
