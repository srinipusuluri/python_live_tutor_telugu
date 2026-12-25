"""Python Zero-to-Practice (తెలుగు) | 12B · అడ్వాన్స్‌డ్ strings & formatting | పాఠం 76: స్ట్రింగ్ ఇంటర్‌పొలేషన్ (String Interpolation)

Interpolation అంటే మారే విలువలను (dynamic values) text లోకి చొప్పించడం. f-strings తో పాటు, user ఇచ్చే templates కోసం string.Template సురక్షితమైన ఎంపిక. Nested braces వల్ల format ను కూడా dynamic గా మార్చవచ్చు.

Run చేయడానికి:  python 12B_07_string_interpolation.py

ఆశించిన output (Expected output):
    Hello Maya, you have 3 new messages
    [      3.14]
    Shopping list: tea, milk (2 items)
"""

from string import Template

t = Template("Hello $name, you have $count new messages")
print(t.substitute(name="Maya", count=3))

width, prec, value = 10, 2, 3.14159
print(f"[{value:{width}.{prec}f}]")          # మారే width, precision

items = ["tea", "milk"]
print(f"Shopping list: {', '.join(items)} ({len(items)} items)")
