"""Python Zero-to-Practice (తెలుగు) | 02 · ఇన్‌పుట్ & నిర్ణయాలు | పాఠం 06: ఇన్‌పుట్ (Input)

input() user type చేసిన text ను చదివి, దాన్ని string గా తిరిగి ఇస్తుంది (return చేస్తుంది).

సంఖ్యలతో లెక్కలు చేయాల్సినప్పుడు, ఆ result ను int() లేదా float() తో సంఖ్యగా మార్చండి. ఉదాహరణకు Lakshmi తన వయసు 16 అని type చేస్తే, input() నుండి వచ్చేది "16" అనే text మాత్రమే; int("16") చేసినప్పుడే అది 16 అనే సంఖ్య అవుతుంది.

Run చేయడానికి:  python 02_01_input.py

ఆశించిన output (Expected output):
    Your name: Maya
    Your age: 16
    Hello Maya
    Next year you will be 17
"""

name = input("Your name: ")  # ఒక ప్రశ్న అడుగుతుంది; జవాబు string గా దాచబడుతుంది
age_text = input("Your age: ")  # User type చేసిన అంకెలు కూడా text గానే ఉంటాయి
age = int(age_text)  # ఆ text ను పూర్ణ సంఖ్య (int) గా మారుస్తుంది
print("Hello", name)  # User ను పలకరిస్తుంది
print("Next year you will be", age + 1)  # age ఇప్పుడు int కాబట్టి లెక్క పనిచేస్తుంది
