"""Python Zero-to-Practice (తెలుగు) | 11 · ప్రారంభ ప్రాజెక్టులు | పాఠం 55: పాచికలు వేయడం (Dice Roller)

ఒకటి లేదా అంతకంటే ఎక్కువ virtual పాచికలు (dice) వేద్దాం. ఎన్ని పాచికలు వేయాలో program అడుగుతుంది, 1 నుండి 6 వరకు విలువలు తయారుచేస్తుంది, వాటి మొత్తం (total) లెక్కిస్తుంది.

ఉదాహరణకు, Ravi, Lakshmi పాము-నిచ్చెనల ఆట ఆడుతున్నప్పుడు చేతిలో పాచిక లేకపోయినా, ఈ program తో పాచిక వేయొచ్చు.

Run చేయడానికి:  python 11_03_dice_roller.py

ఆశించిన output (Expected output):
    ఉదాహరణ (Example): How many dice should we roll? 3
    Dice: [2, 5, 1]
    Total: 8
"""

# random మనకు పాచిక విలువలు ఇస్తుంది
import random

# ఎన్ని పాచికలో అడిగి, సమాధానాన్ని సంఖ్యగా మారుస్తుంది
count = int(input("How many dice should we roll? "))
# వేయడానికి కనీసం ఒక్క పాచిక అయినా ఉందో లేదో check చేస్తుంది
if count < 1:
    print("Please roll at least one die.")
else:
    # ప్రతి ఫలితాన్ని గుర్తుపెట్టుకోవడానికి ఒక ఖాళీ list
    rolls = []
    # ప్రతి పాచికకు ఒకసారి repeat అవుతుంది
    for die in range(count):
        # పాచిక 1 నుండి 6 వరకు ఒక సంఖ్యను చూపిస్తుంది
        value = random.randint(1, 6)
        # ఈ ఫలితాన్ని list లో దాచుకుంటుంది
        rolls.append(value)
    # ప్రతి పాచికను చూపించి, తర్వాత sum() తో అన్నింటినీ కలుపుతుంది
    print("Dice:", rolls)
    print("Total:", sum(rolls))
