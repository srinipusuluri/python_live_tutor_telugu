"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 95: మ్యాజిక్ మెథడ్స్ (Magic Methods)

__init__, __str__, __add__, __len__ లాంటి magic methods (వీటినే dunder methods అంటారు, అంటే double underscore) వల్ల మీ objects, Python syntax తో (+, == లాంటివి), built-in functions తో (print(), len() లాంటివి) పనిచేస్తాయి.

Run చేయడానికి:  python 12D_09_magic_methods.py

ఆశించిన output (Expected output):
    $10.00
    Money(5.5)
    True
    3
"""

class Money:                                # operators తో పనిచేసే class
    def __init__(self, amount):             # Money తయారైనప్పుడు run అవుతుంది
        self.amount = amount                # amount ను దాచుకుంటుంది
    def __str__(self):                      # print() దీన్ని వాడుతుంది
        return f"${self.amount:.2f}"        # చదవడానికి సులభమైన రూపం, 2 decimals
    def __repr__(self):                     # debugging కోసం repr() దీన్ని వాడుతుంది
        return f"Money({self.amount})"      # developers కు అనువైన రూపం
    def __add__(self, other):               # a + b కోసం run అవుతుంది
        return Money(self.amount + other.amount)  # మొత్తంతో (sum) కొత్త Money ను తిరిగి ఇస్తుంది
    def __eq__(self, other):                # a == b కోసం run అవుతుంది
        return self.amount == other.amount  # amounts ను పోలుస్తుంది

a, b = Money(5.5), Money(4.5)               # రెండు Money objects ను తయారు చేస్తుంది
print(a + b)                                # __add__ ను, తర్వాత __str__ ను వాడుతుంది
print(repr(a))                              # __repr__ ను వాడుతుంది
print(a == Money(5.5))                      # __eq__ ను వాడుతుంది: True

class Playlist:                             # len() తో పనిచేసే class
    def __init__(self, songs):              # Playlist తయారైనప్పుడు run అవుతుంది
        self.songs = songs                  # songs list ను దాచుకుంటుంది
    def __len__(self):                      # len(playlist) కోసం run అవుతుంది
        return len(self.songs)              # songs ను లెక్కిస్తుంది

print(len(Playlist(["a", "b", "c"])))       # 3 ను print చేస్తుంది
