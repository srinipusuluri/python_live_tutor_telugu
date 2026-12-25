"""Python Zero-to-Practice (తెలుగు) | 04 · ఫంక్షన్లు | పాఠం 17: return విలువలు

return ఒక result ను, function ను call చేసిన code కు తిరిగి పంపుతుంది.

Function ఒక విలువను print చేయకుండానే లెక్కించగలదు. Call చేసిన code, return అయిన ఆ result ను ఒక variable లో దాచుకోవచ్చు లేదా వేరే పనికి వాడుకోవచ్చు.

Run చేయడానికి:  python 04_03_return_values.py

ఆశించిన output (Expected output):
    25
    10
"""

def square(number):  # మళ్ళీ వాడుకోగల ఒక function లేదా method ను define చేస్తుంది
    return number * number  # ఈ result ను call చేసిన చోటుకు తిరిగి పంపుతుంది

result = square(5)  # result కు ఒక విలువ ఇస్తున్నాం
print(result)  # ఈ విలువను output లో చూపిస్తుంది
print(square(3) + 1)  # ఈ విలువను output లో చూపిస్తుంది
