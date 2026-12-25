"""Python Zero-to-Practice (తెలుగు) | 06 · స్ట్రింగ్స్ & కలెక్షన్లు | పాఠం 25: స్ట్రింగ్ మెథడ్స్ (String methods)

String methods text మీద తరచుగా చేసే పనులను చేస్తాయి. ఈ ఉదాహరణలో మీరు తరచూ వాడే పది methods ఉన్నాయి:
• strip, upper, lower, title, replace
• split, join, find, count, startswith

Run చేయడానికి:  python 06_04_string_methods.py

ఆశించిన output (Expected output):
    PYTHON IS FUN
    python
    Python Is Fun
    python is powerful
    ['python', 'is', 'fun']
    python-is-fun
    7
    2
    True
"""

text = "  python is fun  "
clean = text.strip()                      # 1. strip(): మొదట్లో, చివర్లో ఉన్న spaces తీసేస్తుంది
print(clean.upper())                      # 2. upper(): అన్నీ capital అక్షరాలు
print("PyThOn".lower())                   # 3. lower(): అన్నీ చిన్న అక్షరాలు
print(clean.title())                      # 4. title(): ప్రతి పదం మొదటి అక్షరం capital
print(clean.replace("fun", "powerful"))   # 5. replace(): ఒక text బదులు ఇంకో text పెడుతుంది
words = clean.split()                     # 6. split(): text ను list గా మారుస్తుంది
print(words)
print("-".join(words))                    # 7. join(): list ను text గా మారుస్తుంది
print(clean.find("is"))                   # 8. find(): text ఏ స్థానంలో (index) ఉందో చెబుతుంది
print(clean.count("n"))                   # 9. count(): ఎన్నిసార్లు వచ్చిందో లెక్కిస్తుంది
print(clean.startswith("py"))             # 10. startswith(): True లేదా False ఇస్తుంది
