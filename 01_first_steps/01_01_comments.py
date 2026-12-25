"""Python Zero-to-Practice (తెలుగు) | 01 · మొదటి అడుగులు | పాఠం 01: వ్యాఖ్యలు (Comments)

Comments అంటే మనుషుల కోసం రాసే గమనికలు (notes). Program run అయ్యేటప్పుడు Python వాటిని పూర్తిగా పక్కన పెడుతుంది (ignore చేస్తుంది).

ఒక్క లైన్ comment కోసం # వాడండి. పెద్ద గమనిక కోసం ప్రతి లైన్‌నూ # తో మొదలుపెట్టవచ్చు, లేదా మొత్తం text ను triple quotes (''' ... ''' లేదా \"\"\" ... \"\"\") మధ్యలో రాయవచ్చు.

మంచి comment కోడ్ ఏం చేస్తుందో మళ్ళీ చెప్పదు; ఆ step ఎందుకు ఉందో చెబుతుంది.

Run చేయడానికి:  python 01_01_comments.py

ఆశించిన output (Expected output):
    Hello, Python!
    Comments never change the output
"""

# ఒక్క లైన్ comment # తో మొదలై, ఆ లైన్ చివరి వరకు ఉంటుంది
print("Hello, Python!")  # Comment ను కోడ్ లైన్ చివర కూడా రాయవచ్చు

# Python లో multi-line comment కి ప్రత్యేక గుర్తు లేదు. రెండు సాధారణ పద్ధతులు:
# 1) ప్రతి లైన్ మొదట్లో # పెట్టండి
# ఇది ఒక పెద్ద గమనికలో మొదటి లైన్
# ఇది అదే గమనికలో రెండో లైన్

# 2) Text ను triple quotes మధ్య రాయండి
"""
ఇది triple double quotes తో రాసిన multi-line comment.
దీన్ని ఎన్ని లైన్లైనా రాయవచ్చు.
Python దీన్ని సాదా text గా చదివి, ఏమీ చేయదు.
"""

print("Comments never change the output")  # ఈ లైన్, మొదటి print() మాత్రమే run అవుతాయి
