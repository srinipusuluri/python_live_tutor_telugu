"""Python Zero-to-Practice (తెలుగు) | 01 · మొదటి అడుగులు | పాఠం 02: print() స్టేట్‌మెంట్

print() సమాచారాన్ని output భాగంలో చూపిస్తుంది. Text, సంఖ్యలు, True/False, lists, variables, ఒకేసారి చాలా విలువలు, ఇలా అన్నింటినీ చూపించగలదు.

Text ను quotes (" " లేదా ' ') లోపల రాయాలి. Layout మార్చడానికి sep, end వాడండి. ఒక వాక్యం లోపల విలువలు పెట్టడానికి f-string (f"...{variable}...") వాడండి.

Python తెలుగు text ను కూడా సులభంగా print చేయగలదు.

Run చేయడానికి:  python 01_02_print_statement.py

ఆశించిన output (Expected output):
    Welcome to Python!
    నమస్కారం! Python తెలుగు కూడా print చేస్తుంది
    15
    3.14
    True
    None
    Hello Ravi
    Name: Ravi Age: 16
    [1, 2, 3]
    {'city': 'Hyderabad'}
    a-b-c
    Loading...done
    
    Line 1
    Line 2
    Tab	separated
    He said "hi"
    Hello Ravi, you are 16 years old.
    Next year you will be 17
    Price: 19.50
    RAVI scored 92%
"""

# 1. రకరకాల విలువలు
print("Welcome to Python!")  # String (text) ఎప్పుడూ quotes లోపల ఉంటుంది
print("నమస్కారం! Python తెలుగు కూడా print చేస్తుంది")  # తెలుగు text కూడా ఓకే
print(10 + 5)  # సంఖ్య: Python ముందు 10 + 5 లెక్కించి, తర్వాత 15 చూపిస్తుంది
print(3.14)  # దశాంశ సంఖ్య (float)
print(True)  # Boolean విలువ (True లేదా False)
print(None)  # None అంటే "విలువ లేదు"

# 2. Variables, ఒకేసారి చాలా విలువలు
name = "Ravi"  # name కు ఒక విలువ ఇస్తున్నాం
age = 16  # age కు ఒక విలువ ఇస్తున్నాం
print("Hello", name)  # Commas తో వేరు చేసిన విలువల మధ్య ఒక space వస్తుంది
print("Name:", name, "Age:", age)  # Text, variables ను ఒకే print() లో కలపవచ్చు

# 3. Collections రాసినట్టే print అవుతాయి
print([1, 2, 3])  # ఒక list
print({"city": "Hyderabad"})  # ఒక dictionary

# 4. sep, end తో layout మార్చండి
print("a", "b", "c", sep="-")  # sep విలువల మధ్య గుర్తును మారుస్తుంది (default: space)
print("Loading", end="...")  # end text తర్వాత ఏం రావాలో చెబుతుంది (default: కొత్త లైన్)
print("done")  # end="..." వల్ల ఇది అదే లైన్‌లో కొనసాగుతుంది
print()  # ఖాళీ print() ఒక ఖాళీ లైన్ ఇస్తుంది
print("Line 1\nLine 2")  # \n text లోపల కొత్త లైన్ మొదలుపెడుతుంది
print("Tab\tseparated")  # \t ఒక tab ఖాళీ ఇస్తుంది
print('He said "hi"')  # Single quotes వాడితే లోపల double quotes రాయవచ్చు

# 5. f-strings: quotes ముందు f రాయండి, variables ను { } లోపల పెట్టండి
print(f"Hello {name}, you are {age} years old.")  # {name}, {age} వాటి విలువలతో మారిపోతాయి
print(f"Next year you will be {age + 1}")  # { } లోపల లెక్కలు కూడా చేయవచ్చు
price = 19.5  # ఒక దశాంశ సంఖ్య
print(f"Price: {price:.2f}")  # :.2f సరిగ్గా 2 దశాంశ స్థానాలు చూపిస్తుంది
print(f"{name.upper()} scored {92/100:.0%}")  # Methods, percentages కూడా వాడవచ్చు
