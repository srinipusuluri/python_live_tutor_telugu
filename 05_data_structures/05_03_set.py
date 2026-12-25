"""Python Zero-to-Practice (తెలుగు) | 05 · డేటా స్ట్రక్చర్లు | పాఠం 20: సెట్ (Set)

Set అంటే క్రమం లేని (unordered), ఒకేలాంటివి లేని (unique) విలువల collection. ఇప్పటికే ఉన్న విలువను మళ్ళీ జోడిస్తే ఇంకో copy రాదు.

Sets లో union (కలయిక), intersection (ఉమ్మడి భాగం), difference (తేడా) operations చేయవచ్చు.

Run చేయడానికి:  python 05_03_set.py

ఆశించిన output (Expected output):
    ['blue', 'green', 'red']
    ['blue', 'green', 'red', 'yellow']
    {2, 3}
"""

colors = {"red", "blue", "red", "green"}  # colors కు ఒక విలువ ఇస్తున్నాం
print(sorted(colors))  # ఈ విలువను output లో చూపిస్తుంది
colors.add("yellow")  # ఈ పని చేయడానికి method ను call చేస్తున్నాం
print(sorted(colors))  # ఈ విలువను output లో చూపిస్తుంది
print({1, 2, 3} & {2, 3, 4})  # ఈ విలువను output లో చూపిస్తుంది
