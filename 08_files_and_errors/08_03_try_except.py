"""Python Zero-to-Practice (తెలుగు) | 08 · ఫైల్స్ & ఎర్రర్లు | పాఠం 38: try / except తో error handling

try block లో exception (error) రావచ్చు అనిపించే కోడ్ ఉంటుంది. ఆ error కు సరిపోయే except దాన్ని handle చేస్తుంది. దాంతో program అనుకోకుండా ఆగిపోకుండా, ఆ పరిస్థితికి తగ్గట్టు స్పందించగలుగుతుంది.

ఉదాహరణకు, వయసు అడిగినప్పుడు Ravi సంఖ్య బదులు "పదహారు" అని type చేస్తే, int() ValueError ఇస్తుంది. except ValueError ఆ error ను పట్టుకుని, సరైన సంఖ్య ఇవ్వమని చెబుతుంది.

Run చేయడానికి:  python 08_03_try_except.py

ఆశించిన output (Expected output):
    Please provide a valid whole number.
"""

try:  # Exception (error) రావచ్చు అనిపించే కోడ్ ఇక్కడ మొదలవుతుంది
    number = int("not-a-number")  # number కు ఒక విలువ ఇస్తున్నాం
except ValueError:  # ఇక్కడ చెప్పిన exception ను handle చేస్తుంది
    print("Please provide a valid whole number.")  # ఈ విలువను output లో చూపిస్తుంది
