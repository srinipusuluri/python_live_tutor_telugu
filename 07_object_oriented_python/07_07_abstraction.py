"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 33: అబ్‌స్ట్రాక్షన్ (Abstraction)

Abstraction ముఖ్యమైన operations ను మాత్రమే బయటకు చూపిస్తుంది. అవి లోపల ఎలా జరుగుతాయో (implementation details) దాచిపెడుతుంది. Abstract base classes ను define చేయడానికి Python లోని abc module, ABC మరియు abstractmethod ను ఇస్తుంది.

ఉదాహరణకు TV remote లో button నొక్కితే channel మారుతుంది. లోపల ఏం జరుగుతుందో మనకు తెలియాల్సిన అవసరం లేదు.

Run చేయడానికి:  python 07_07_abstraction.py

ఆశించిన output (Expected output):
    16
"""

from abc import ABC, abstractmethod  # ఈ module నుంచి ఎంచుకున్న పేర్లను import చేస్తుంది

class Shape(ABC):  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    @abstractmethod  # కింద ఉన్న definition కు ఈ decorator ను వర్తింపజేస్తుంది
    def area(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        pass  # Placeholder statement; కావాలనే ఏమీ చేయదు

class Square(Shape):  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def __init__(self, side):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        self.side = side  # self.side కు ఒక విలువ ఇస్తున్నాం
    def area(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        return self.side ** 2  # ఈ result ను పిలిచిన చోటికి తిరిగి పంపుతుంది (return)

print(Square(4).area())  # ఈ విలువను output లో చూపిస్తుంది
