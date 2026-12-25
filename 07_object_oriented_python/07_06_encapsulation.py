"""Python Zero-to-Practice (తెలుగు) | 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) | పాఠం 32: ఎన్‌క్యాప్సులేషన్ (Encapsulation)

Encapsulation అంటే data ను, ఆ data మీద పనిచేసే methods ను ఒకచోట కలిపి ఉంచడం.

Python లో పేర్లకు కొన్ని సంప్రదాయాలు (conventions) ఉన్నాయి:
• _name అంటే ఇది internal use (లోపలి ఉపయోగం) కోసం.
• __name వాడితే name mangling జరుగుతుంది.

కొన్ని ఇతర languages లాగా Python కఠినమైన private access ను బలవంతంగా అమలుచేయదు.

ఉదాహరణకు Lakshmi bank account లో balance ను నేరుగా మార్చకుండా, deposit() లాంటి method ద్వారా మారుస్తాం.

Run చేయడానికి:  python 07_06_encapsulation.py

ఆశించిన output (Expected output):
    150
"""

class BankAccount:  # ఒక class ను define చేస్తుంది (objects కోసం blueprint)
    def __init__(self, balance):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        self._balance = balance  # అంతర్గత ఉపయోగం (internal use) కోసం అనే సంప్రదాయం

    def deposit(self, amount):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        if amount > 0:  # ఒక షరతును పరీక్షిస్తుంది; నిజమైతే లోపలి (indented) block ను run చేస్తుంది
            self._balance += amount  # ఇప్పటికే ఉన్న variable విలువను update చేస్తుంది

    def get_balance(self):  # మళ్ళీ మళ్ళీ వాడుకునే function లేదా method ను define చేస్తుంది
        return self._balance  # ఈ result ను పిలిచిన చోటికి తిరిగి పంపుతుంది (return)

account = BankAccount(100)  # account కు ఒక విలువ ఇస్తున్నాం
account.deposit(50)  # ఈ పని చేయడానికి ఈ method ను పిలుస్తుంది (call చేస్తుంది)
print(account.get_balance())  # ఈ విలువను output లో చూపిస్తుంది
