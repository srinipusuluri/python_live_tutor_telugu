"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 174: C4. Descriptors మరియు @property

❓ Interview ప్రశ్న: @property లోపల ఎలా పనిచేస్తుంది? descriptor అంటే ఏమిటి?

✅ సమాధానం: descriptor అంటే __get__ ను, అవసరమైతే __set__ లేదా __delete__ ను కూడా నిర్వచించే object; దాన్ని class attribute గా పెడతారు. ఆ attribute ను access చేసినప్పుడు Python ఈ methods ను call చేస్తుంది. property, classmethod, staticmethod, మామూలు methods కూడా descriptors తోనే తయారయ్యాయి. మీ సొంత descriptor రాస్తే, ఒకే validation logic ను చాలా attributes కి మళ్ళీ మళ్ళీ వాడుకోవచ్చు.

Run చేయడానికి:  python A6_C4_descriptors_and_property.py

ఆశించిన output (Expected output):
    10
    Error: must be positive
"""

class Positive:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name
    def __get__(self, obj, owner):
        return getattr(obj, self.private_name)
    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError("must be positive")
        setattr(obj, self.private_name, value)

class Product:
    price = Positive()          # మళ్ళీ మళ్ళీ వాడుకోగలిగే validation
    def __init__(self, price):
        self.price = price

p = Product(10)
print(p.price)
try:
    p.price = -1
except ValueError as err:
    print("Error:", err)
