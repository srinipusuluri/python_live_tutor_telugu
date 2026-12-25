"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 117: Strategy ప్యాటర్న్

Strategy ఒక behavioral pattern. మిగతా కోడ్ అలాగే ఉంచి, ఒక algorithm బదులు ఇంకో algorithm ను మార్చి పెట్టుకోవడానికి (swap చేయడానికి) ఇది వీలు కల్పిస్తుంది.

ఉదాహరణకు, ఒకే bill కు సాధారణ ధర, student discount, holiday offer, ఇలా వేర్వేరు rules వేయవచ్చు.

Run చేయడానికి:  python 12F_08_strategy.py

ఆశించిన output (Expected output):
    regular 100
    student 80.0
    holiday 90
"""

def regular(price):                     # ప్రతి strategy ఒక ధర (pricing) rule
    return price

def student(price):
    return price * 0.8

def holiday(price):
    return price - 10

def checkout(price, strategy):          # ఏ rule తో అయినా పనిచేస్తుంది
    return strategy(price)

for rule in (regular, student, holiday):
    print(rule.__name__, checkout(100, rule))
