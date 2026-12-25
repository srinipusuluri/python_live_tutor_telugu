"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 197: B7. Data కోసం dataclasses వాడండి

✅ మంచి పద్ధతి: ఒక class ఎక్కువగా data ను నిల్వ చేయడానికే అయితే, @dataclass వాడండి. __init__, __repr__, __eq__ ను Python మీ కోసం రాస్తుంది, కాబట్టి maintain చేయాల్సిన code తక్కువ, తప్పులు కూడా తక్కువ.

మారకూడని విలువల కోసం frozen=True, list defaults కోసం field(default_factory=list) వాడండి.

Run చేయడానికి:  python A8_B7_use_dataclasses_for_data_containers.py

ఆశించిన output (Expected output):
    Point(x=2, y=3)
    True
    Student(name='Asha', grade=1, courses=['Python'])
    Cannot change a frozen dataclass: FrozenInstanceError
"""

from dataclasses import dataclass, field

@dataclass(frozen=True)
class Point:
    x: float
    y: float

@dataclass
class Student:
    name: str
    grade: int = 1
    courses: list[str] = field(default_factory=list)   # సురక్షితమైన list default

p = Point(2, 3)
print(p)
print(p == Point(2, 3))

s = Student("Asha")
s.courses.append("Python")
print(s)

try:
    p.x = 10
except Exception as error:
    print("Cannot change a frozen dataclass:", type(error).__name__)
