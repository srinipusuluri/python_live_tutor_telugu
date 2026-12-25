"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 187: R7. User input ను validate చేయడం

❓ Interview ప్రశ్న: Emails, phone numbers లాంటి user input ను ఎలా validate చేస్తారు?

✅ సమాధానం: ప్రాథమిక format కోసం regular expressions వాడండి. Data ను normalize చేయండి (email ను lowercase లోకి, phone లో అంకెలు మాత్రమే). తప్పుగా ఉంటే స్పష్టమైన ఒక custom exception ను raise చేయండి. Regex కేవలం ఆకారాన్ని (shape) మాత్రమే చెక్ చేస్తుంది, అందుకే నిజమైన systems ఒక message పంపి email ను confirm కూడా చేస్తాయి.

Run చేయడానికి:  python A7_R7_validate_user_input.py

ఆశించిన output (Expected output):
    {'email': 'ana@example.com', 'phone': '2145550199'}
    Rejected: Invalid email: bad-email
    Rejected: Phone must have 10 digits: 555
"""

import re

class ValidationError(Exception):
    pass

def validate_user(email, phone):
    if not re.fullmatch(r"[\w.+-]+@[\w-]+\.[\w.]+", email):
        raise ValidationError(f"Invalid email: {email}")
    digits = re.sub(r"\D", "", phone)
    if len(digits) != 10:
        raise ValidationError(f"Phone must have 10 digits: {phone}")
    return {"email": email.lower(), "phone": digits}

samples = [("Ana@Example.com", "(214) 555-0199"), ("bad-email", "2145550199"), ("a@b.co", "555")]
for email, phone in samples:
    try:
        print(validate_user(email, phone))
    except ValidationError as err:
        print("Rejected:", err)
