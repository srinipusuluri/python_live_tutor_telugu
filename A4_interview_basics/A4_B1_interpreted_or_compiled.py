"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 151: B1. Interpreted లేదా compiled?

❓ Interview ప్రశ్న: Python ఒక interpreted language ఆ, లేక compiled language ఆ?

✅ సమాధానం: ఒక రకంగా రెండూ. Python ముందుగా మీ source code ను bytecode గా compile చేస్తుంది, తర్వాత Python virtual machine ఆ bytecode ను interpret చేస్తుంది. అలాగే ఇది dynamically typed: variable కు స్థిరమైన type ఉండదు, value కు type ఉంటుంది.

Run చేయడానికి:  python A4_B1_interpreted_or_compiled.py

ఆశించిన output (Expected output):
    int
    str
    code 3
"""

x = 10                      # x ఒక int ను సూచిస్తుంది
print(type(x).__name__)
x = "ten"                   # అదే పేరు, ఇప్పుడు str: ఇదే dynamic typing
print(type(x).__name__)

code = compile("1 + 2", "<demo>", "eval")   # source text -> bytecode object
print(type(code).__name__, eval(code))
