"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 157: B7. Truthy, falsy values

❓ Interview ప్రశ్న: Python లో truthy, falsy values అంటే ఏమిటి?

✅ సమాధానం: ప్రతి object కు ఒక truth value ఉంటుంది. Falsy values: False, None, సున్నా (0, 0.0), ఖాళీ containers లేదా strings ('', [], {}, set(), ()). దాదాపు మిగతావన్నీ truthy. అందుకే 'if len(items) > 0' బదులు 'if items:' అని రాయవచ్చు.

Run చేయడానికి:  python A4_B7_truthy_and_falsy_values.py

ఆశించిన output (Expected output):
    0 -> False
    1 -> True
    '' -> False
    'a' -> True
    [] -> False
    [0] -> True
    None -> False
    0.0 -> False
    Guest
"""

for value in [0, 1, "", "a", [], [0], None, 0.0]:
    print(repr(value), "->", bool(value))

name = ""
print(name or "Guest")            # 'or' మొదటి truthy value ను ఇస్తుంది
