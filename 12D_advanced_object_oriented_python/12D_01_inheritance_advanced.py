"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 87: వారసత్వం లోతుగా (Inheritance, advanced)

Child class ఒక parent class ను విస్తరించవచ్చు (extend), super() తో parent కోడ్ ను పిలవవచ్చు. ప్రవర్తనను (behavior) పంచుకుంటూనే, ప్రత్యేకమైన కొత్త features జోడించడానికి దీన్ని వాడండి.

కోడ్‌లో Manager అనేది Employee నుంచి వారసత్వం పొందుతుంది. name, salary setup ను parent నుంచి తీసుకుని, team అనే కొత్త విషయం జోడిస్తుంది.

Run చేయడానికి:  python 12D_01_inheritance_advanced.py

ఆశించిన output (Expected output):
    Sam earns 90000 and manages 2 people
    True
"""

class Employee:                              # parent class ను define చేస్తుంది
    def __init__(self, name, salary):        # Employee ను తయారు చేసినప్పుడు run అవుతుంది
        self.name = name                     # name ను ఈ object లో దాచుకుంటుంది
        self.salary = salary                 # salary ను ఈ object లో దాచుకుంటుంది
    def describe(self):                      # child classes వారసత్వంగా పొందే method
        return f"{self.name} earns {self.salary}"  # data నుంచి ఒక వాక్యం తయారు చేస్తుంది

class Manager(Employee):                     # Manager, Employee నుంచి వారసత్వం పొందుతుంది
    def __init__(self, name, salary, team):  # Manager కు team కూడా అవసరం
        super().__init__(name, salary)       # parent setup ను మళ్ళీ వాడుకుంటుంది
        self.team = team                     # కొత్త attribute ను జోడిస్తుంది
    def describe(self):                      # parent method ను override చేస్తుంది (కొత్తగా రాస్తుంది)
        return super().describe() + f" and manages {len(self.team)} people"  # parent వాక్యం + అదనపు వివరం

m = Manager("Sam", 90000, ["Ana", "Bo"])     # 2 మంది ఉన్న ఒక Manager ను తయారు చేస్తుంది
print(m.describe())                          # Manager యొక్క describe() ను run చేస్తుంది
print(isinstance(m, Employee))               # True: Manager కూడా ఒక Employee నే
