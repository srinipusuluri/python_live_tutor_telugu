"""Python Zero-to-Practice (తెలుగు) | 02 · ఇన్‌పుట్ & నిర్ణయాలు | పాఠం 07: అవుట్‌పుట్ (Output)

Output అంటే program మనకు తిరిగి ఇచ్చే సమాచారం. print() అన్నిటికంటే సులభమైన output సాధనం.

• ఒకేసారి చాలా విలువలను print చేయగలదు.
• sep, end తో విలువల మధ్య ఖాళీని, లైన్ చివర ఏం రావాలో నియంత్రించవచ్చు.
• f-strings తో విలువలను format చేయవచ్చు.

Run చేయడానికి:  python 02_02_output.py

ఆశించిన output (Expected output):
    Hello, Maya
    2026-12-31
    Loading... done
    Maya scored 92.5 points.
    Two decimals: 92.50
"""

name = "Maya"
score = 92.5

print("Hello,", name)  # Commas తో ఇచ్చిన చాలా విలువలు, మధ్యలో ఒక space తో print అవుతాయి
print("2026", "12", "31", sep="-")  # sep విలువల మధ్య ఏం రావాలో మారుస్తుంది
print("Loading", end="... ")  # end సాధారణంగా వచ్చే కొత్త లైన్ బదులు ఈ text ను పెడుతుంది
print("done")  # ఇది అదే లైన్‌లో కొనసాగుతుంది
print(f"{name} scored {score} points.")  # f-string: variables {braces} లోపల ఉంటాయి
print(f"Two decimals: {score:.2f}")  # :.2f దశాంశ బిందువు తర్వాత 2 అంకెలు చూపిస్తుంది
