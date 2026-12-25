"""Python Zero-to-Practice (తెలుగు) | 11 · ప్రారంభ ప్రాజెక్టులు | పాఠం 53: పాస్‌వర్డ్ జనరేటర్ (Password Generator)

బలమైన random password ను తయారుచేసే ఒక password generator ను నిర్మిద్దాం. ఈ project లో strings, loops, user input, ఇంకా Python లోని secrets module కలిసి పనిచేస్తాయి. Security కి సంబంధించిన (భద్రత ముఖ్యమైన) random ఎంపికల కోసమే secrets module ను తయారుచేశారు.

Run చేయడానికి:  python 11_01_password_generator.py

ఆశించిన output (Expected output):
    ఉదాహరణ (Example): Password length (minimum 8): 12
    Your sample password: (12 randomly selected characters)
"""

# string లో letters, digits, symbols యొక్క తయారుగా ఉన్న groups ఉంటాయి
import string
# secrets ఊహించడానికి కష్టమైన random ఎంపికలు చేస్తుంది
import secrets

# Length ను అడుగుతుంది. input() text ఇస్తుంది, కాబట్టి int() దాన్ని సంఖ్యగా మారుస్తుంది
length = int(input("Password length (minimum 8): "))
# చిన్న passwords బలహీనంగా ఉంటాయి, కాబట్టి length 8 కంటే తక్కువ అయితే ఆపేస్తుంది
if length < 8:
    print("Choose at least 8 characters.")
else:
    # అనుమతించిన అన్ని characters ను కలిపి ఒక పెద్ద string గా చేస్తుంది
    characters = string.ascii_letters + string.digits + string.punctuation
    # ఖాళీ password తో మొదలుపెట్టి, దాన్ని కొంచెం కొంచెంగా నిర్మిస్తాం
    password = ""
    # ప్రతి character కి ఒకసారి repeat అవుతుంది (_ అంటే counter మనకు అవసరం లేదు)
    for _ in range(length):
        # ఒక random character ను ఎంచుకుని చివర్లో కలుపుతుంది
        password += secrets.choice(characters)
    # పూర్తయిన password ను చూపిస్తుంది
    print("Your sample password:", password)
