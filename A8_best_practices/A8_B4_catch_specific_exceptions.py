"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 194: B4. నిర్దిష్ట exceptions ను catch చేయండి

✅ మంచి పద్ధతి: మీరు handle చేయగలిగే అత్యంత నిర్దిష్టమైన exception ను (ValueError, KeyError, FileNotFoundError) catch చేయండి, try block ను చిన్నగా ఉంచండి.

❌ ఇలా చేయకండి: నిజమైన bugs ను దాచేసే bare except: లేదా except Exception: వద్దు. సమస్యను మీరు సరిచేయలేకపోతే, error ను పైకి వెళ్ళనివ్వండి (propagate), లేదా దాన్ని log చేసి మళ్ళీ raise చేయండి.

Run చేయడానికి:  python A8_B4_catch_specific_exceptions.py

ఆశించిన output (Expected output):
    42
    'forty' is not a whole number
    None
    language: en
"""

def parse_age(text):
    try:
        age = int(text)                 # risky line మాత్రమే try లోపల ఉంది
    except ValueError:
        print(f"'{text}' is not a whole number")
        return None
    else:
        return age                      # error రానప్పుడు మాత్రమే run అవుతుంది

print(parse_age("42"))
print(parse_age("forty"))

settings = {"theme": "dark"}
try:
    language = settings["language"]
except KeyError:
    language = "en"                     # స్పష్టమైన, ముందే ఊహించిన ప్రత్యామ్నాయ విలువ (fallback)
print("language:", language)
