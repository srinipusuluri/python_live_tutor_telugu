"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 90: ఎన్‌క్యాప్సులేషన్ లోతుగా (Encapsulation, advanced)

Encapsulation ఒక object లోని data ను కాపాడుతుంది. పేరు ముందు ఒక underscore (_) ఉంటే, అది లోపలి (internal) విషయం అని గుర్తు. రెండు underscores (__) ఉంటే Python, name mangling (పేరును మార్చి దాచడం) చేస్తుంది, దాంతో పొరపాటున బయటి నుంచి వాడటం కష్టమవుతుంది.

ఉదాహరణకు, బ్యాంకు ఖాతాలో balance ను ఎవరూ నేరుగా మార్చలేరు; deposit లాంటి సురక్షిత పద్ధతుల ద్వారానే అది మారుతుంది.

Run చేయడానికి:  python 12D_04_encapsulation_advanced.py

ఆశించిన output (Expected output):
    150
    Cannot read __balance directly
    150
"""

class BankAccount:                           # తన balance ను కాపాడే class
    def __init__(self, balance):             # account తయారైనప్పుడు run అవుతుంది
        self.__balance = balance             # రెండు underscores: private లాంటిది

    def deposit(self, amount):               # డబ్బు జోడించే సురక్షిత మార్గం
        if amount <= 0:                      # సున్నా లేదా negative మొత్తాలను తిరస్కరిస్తుంది
            raise ValueError("Deposit must be positive")  # error message తో ఆపేస్తుంది
        self.__balance += amount             # దాచిన balance ను update చేస్తుంది

    def balance(self):                       # balance ను చదివే సురక్షిత మార్గం
        return self.__balance                # దాచిన విలువను తిరిగి ఇస్తుంది

acct = BankAccount(100)                      # 100 తో ఒక account తెరుస్తుంది
acct.deposit(50)                             # method ద్వారా 50 జోడిస్తుంది
print(acct.balance())                        # 150 ను print చేస్తుంది
try:                                         # fail అయ్యే పనిని ప్రయత్నిస్తుంది
    print(acct.__balance)                    # బయటి కోడ్ ఈ పేరును వాడలేదు
except AttributeError:                       # Python AttributeError ఇస్తుంది
    print("Cannot read __balance directly")  # అందుకే అర్థమయ్యే message ను print చేస్తాం
print(acct._BankAccount__balance)            # మార్చబడిన (mangled) పేరు (నిజమైన కోడ్‌లో దీన్ని వాడకండి)
