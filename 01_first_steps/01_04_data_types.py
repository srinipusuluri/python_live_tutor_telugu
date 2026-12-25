"""Python Zero-to-Practice (తెలుగు) | 01 · మొదటి అడుగులు | పాఠం 04: డేటా టైప్స్ (Data types)

Data type ఒక విలువ ఏ రకమైనదో చెబుతుంది. మొదట్లో నేర్చుకోవాల్సిన ముఖ్యమైన types ఇవి:
• int: పూర్ణ సంఖ్యలు (16, -3, 2026)
• float: దశాంశ సంఖ్యలు (19.99, 3.14)
• str: text ("Ravi", "నమస్కారం")
• bool: True లేదా False
• NoneType: విలువ లేదు (None)

Run చేయడానికి:  python 01_04_data_types.py

ఆశించిన output (Expected output):
    <class 'int'>
    <class 'float'>
    <class 'str'>
    <class 'bool'>
    <class 'NoneType'>
"""

age = 16             # int: పూర్ణ సంఖ్యలు
price = 19.99        # float: దశాంశ సంఖ్యలు
name = "Ravi"        # str: text
is_student = True   # bool: True లేదా False
nothing = None       # NoneType: విలువ లేదని చెబుతుంది
print(type(age))     # type(): ఒక విలువ type ను చెప్పే built-in function
print(type(price))  # ఈ విలువను output లో చూపిస్తుంది
print(type(name))  # ఈ విలువను output లో చూపిస్తుంది
print(type(is_student))  # ఈ విలువను output లో చూపిస్తుంది
print(type(nothing))  # ఈ విలువను output లో చూపిస్తుంది
