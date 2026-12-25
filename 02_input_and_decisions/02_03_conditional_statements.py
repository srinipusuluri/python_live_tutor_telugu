"""Python Zero-to-Practice (తెలుగు) | 02 · ఇన్‌పుట్ & నిర్ణయాలు | పాఠం 08: షరతులు (Conditional statements)

Conditional statements వల్ల program ఏ block ను run చేయాలో ఎంచుకోగలదు.

• if మొదటి condition ను పరీక్షిస్తుంది.
• elif, దాని ముందున్న conditions అన్నీ False అయినప్పుడు మాత్రమే, ఇంకో condition ను పరీక్షిస్తుంది.
• else మిగిలిన అన్ని సందర్భాలనూ చూసుకుంటుంది.

and, or, not తో conditions ను కలపవచ్చు. ఉదాహరణ: Ravi కి 90 లేదా అంతకంటే ఎక్కువ marks వస్తే Grade A, 70 లేదా అంతకంటే ఎక్కువ వస్తే Grade B, లేకపోతే ఇంకా practice చేయాలి.

Run చేయడానికి:  python 02_03_conditional_statements.py

ఆశించిన output (Expected output):
    Grade B
    Entry allowed
    Weekday: True
"""

score = 82
if score >= 90:  # మొదటి condition True అయితే ఇది run అవుతుంది
    print("Grade A")
elif score >= 70:  # పైన ఉన్న condition False అయితేనే దీన్ని పరీక్షిస్తుంది
    print("Grade B")
else:  # ఏ condition కూడా సరిపోలకపోతే ఇది run అవుతుంది
    print("Keep practicing")

age = 20
has_id = True
if age >= 18 and has_id:  # and: రెండు వైపులా True కావాలి
    print("Entry allowed")
else:
    print("Entry not allowed")

is_weekend = False
print("Weekday:", not is_weekend)  # not, True/False ను తిరగేస్తుంది
