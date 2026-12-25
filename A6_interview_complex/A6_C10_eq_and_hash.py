"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 180: C10. __eq__ మరియు __hash__

❓ Interview ప్రశ్న: __eq__, __hash__ కలిసి ఎలా పనిచేస్తాయి? ఒక object ఎప్పుడు dictionary key అవ్వగలదు?

✅ సమాధానం: hashable objects కు ఎప్పటికీ మారని __hash__ ఉంటుంది, సమానమైన objects కు సమానమైన hashes ఉండాలి. __hash__ లేకుండా __eq__ మాత్రమే define చేస్తే, Python __hash__ ను None గా పెడుతుంది, ఆ class unhashable అవుతుంది. objects ను dict keys గా లేదా set సభ్యులుగా వాడాలంటే, మారని (immutable) ఒకే fields ఆధారంగా రెండింటినీ define చేయండి.

Run చేయడానికి:  python A6_C10_eq_and_hash.py

ఆశించిన output (Expected output):
    True
    1
    Error: unhashable type: 'Bad'
"""

class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __eq__(self, other):
        return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)
    def __hash__(self):
        return hash((self.x, self.y))

seen = {Point(1, 2)}
print(Point(1, 2) in seen)
print(len({Point(1, 2), Point(1, 2)}))      # duplicates ఒక్కటిగా కలిసిపోతాయి

class Bad:
    def __eq__(self, other):
        return True                          # __hash__ లేదు -> unhashable

try:
    {Bad()}
except TypeError as err:
    print("Error:", err)
