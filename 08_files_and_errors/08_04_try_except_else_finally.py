"""Python Zero-to-Practice (తెలుగు) | 08 · ఫైల్స్ & ఎర్రర్లు | పాఠం 39: try / except / else / finally బ్లాక్‌లు

try block ఏ exception లేకుండా పూర్తయినప్పుడు మాత్రమే else run అవుతుంది. Exception వచ్చినా రాకపోయినా finally మాత్రం ఎప్పుడూ run అవుతుంది, కాబట్టి cleanup పనులకు (చివర్లో తప్పకుండా చేయాల్సిన పనులు) ఇది బాగా ఉపయోగపడుతుంది.

• try: ప్రయత్నించే కోడ్
• except: error వస్తే run అవుతుంది
• else: error రాకపోతే run అవుతుంది
• finally: ఏం జరిగినా చివర్లో run అవుతుంది

Run చేయడానికి:  python 08_04_try_except_else_finally.py

ఆశించిన output (Expected output):
    Result: 4.0
    Calculation finished
"""

try:  # Exception (error) రావచ్చు అనిపించే కోడ్ ఇక్కడ మొదలవుతుంది
    result = 12 / 3  # result కు ఒక విలువ ఇస్తున్నాం
except ZeroDivisionError:  # ఇక్కడ చెప్పిన exception ను handle చేస్తుంది
    print("Cannot divide by zero")  # ఈ విలువను output లో చూపిస్తుంది
else:  # మిగిలిన సందర్భం (error రాకపోతే) ఇక్కడ run అవుతుంది
    print("Result:", result)  # ఈ విలువను output లో చూపిస్తుంది
finally:  # ఈ cleanup block ఎప్పుడూ run అవుతుంది
    print("Calculation finished")  # ఈ విలువను output లో చూపిస్తుంది
