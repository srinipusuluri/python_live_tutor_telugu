"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 122: 02. Password తయారీ (Password Generator)

మీకు కావలసిన పొడవు (length) తో సురక్షితమైన random passwords తయారుచేయండి. ఇది random బదులు secrets module ను వాడుతుంది. secrets ప్రత్యేకంగా భద్రత (security) కోసమే తయారుచేయబడింది.

Run చేయడానికి:  python A1_02_password_generator.py

ఆశించిన output (Expected output):
    ఉదాహరణ (ప్రతిసారి వేరుగా వస్తుంది):
    k8#Tq2!mZp5@Wr9x
    b7Hn3QdV
"""

# secrets ఊహించడానికి కష్టమైన random ఎంపికలు ఇస్తుంది
import secrets
# string లో ముందే తయారైన letters, digits ఉంటాయి
import string

# length, use_symbols కు default విలువలు ఉన్నాయి, కాబట్టి రెండూ ఇవ్వకపోయినా పర్వాలేదు (optional)
def generate_password(length=12, use_symbols=True):
    # password మరీ చిన్నదిగా ఉంటే ముందే ఆపేస్తుంది
    if length < 4:
        raise ValueError("Use at least 4 characters")
    # ముందు letters, digits తో మొదలుపెడుతుంది
    alphabet = string.ascii_letters + string.digits
    # అడిగినప్పుడు మాత్రమే symbols జోడిస్తుంది
    if use_symbols:
        alphabet += "!@#$%^&*"
    # password check లో pass అయ్యేవరకు మళ్లీ మళ్లీ ప్రయత్నిస్తుంది
    while True:
        # length సార్లు, ప్రతిసారి ఒక random character ఎంచుకుంటుంది
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        # lowercase, uppercase, ఒక digit అన్నీ ఉన్నాయో లేదో చూసుకుంటుంది
        if (any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)):
            # check pass అయింది, కాబట్టి password ను తిరిగి ఇస్తుంది
            return password

# వేర్వేరు settings తో రెండుసార్లు ప్రయత్నించండి
print(generate_password(16))
print(generate_password(8, use_symbols=False))
