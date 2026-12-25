"""Python Zero-to-Practice (తెలుగు) | 01 · మొదటి అడుగులు | పాఠం 05: ఆపరేటర్లు (Operators)

Operators విలువల మీద పనులు చేస్తాయి.
• Arithmetic operators లెక్కలు చేస్తాయి (+ - * / %).
• Comparison operators రెండు విలువలను పోలుస్తాయి (== != > <).
• Logical operators షరతులను (conditions) కలుపుతాయి (and, or, not).
• Assignment operators variables ను update చేస్తాయి (= +=).

Run చేయడానికి:  python 01_05_operators.py

ఆశించిన output (Expected output):
    Add: 13
    Multiply: 30
    Remainder: 1
    Greater? True
    Both true? True
"""

a = 10  # a కు ఒక విలువ ఇస్తున్నాం
b = 3  # b కు ఒక విలువ ఇస్తున్నాం
print("Add:", a + b)  # కూడిక
print("Multiply:", a * b)  # గుణకారం
print("Remainder:", a % b)  # 10 ని 3 తో భాగిస్తే వచ్చే శేషం
print("Greater?", a > b)  # a, b కంటే పెద్దదా? (True/False)
print("Both true?", a > 5 and b < 5)  # రెండు షరతులూ నిజమేనా?
