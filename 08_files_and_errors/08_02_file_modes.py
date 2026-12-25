"""Python Zero-to-Practice (తెలుగు) | 08 · ఫైల్స్ & ఎర్రర్లు | పాఠం 37: ఫైల్ మోడ్స్ (File modes)

File ను open చేసినప్పుడు ఏం జరగాలో mode నిర్ణయిస్తుంది. సాధారణ modes:
• r: file ను చదువుతుంది.
• w: file లో రాస్తుంది, ఇప్పటికే ఉన్న content ను తీసేసి కొత్తది పెడుతుంది.
• a: చివర జోడిస్తుంది (append).
• x: కొత్త file సృష్టిస్తుంది. File ఇప్పటికే ఉంటే fail అవుతుంది (error వస్తుంది).

Binary కోసం b, text కోసం t జోడించండి.

Run చేయడానికి:  python 08_02_file_modes.py

ఆశించిన output (Expected output):
    First line
    Added with append
"""

with open("mode_demo.txt", "w") as f:  # ఒక resource ను తెరిచి వాడుతుంది; పని అయ్యాక ఆటోమేటిక్‌గా close చేస్తుంది
    f.write("First line\n")  # ఒక లైన్ రాస్తుంది (w పాత content ను తీసేస్తుంది)
with open("mode_demo.txt", "a") as f:  # ఒక resource ను తెరిచి వాడుతుంది; పని అయ్యాక ఆటోమేటిక్‌గా close చేస్తుంది
    f.write("Added with append\n")  # చివర ఒక లైన్ జోడిస్తుంది (a పాత content ను ఉంచుతుంది)
with open("mode_demo.txt", "r") as f:  # ఒక resource ను తెరిచి వాడుతుంది; పని అయ్యాక ఆటోమేటిక్‌గా close చేస్తుంది
    print(f.read())  # ఈ విలువను output లో చూపిస్తుంది
