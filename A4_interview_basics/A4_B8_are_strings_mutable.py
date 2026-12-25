"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 158: B8. Strings mutable ఆ?

❓ Interview ప్రశ్న: strings mutable ఆ? ఒక string ను ఎలా మారుస్తారు?

✅ సమాధానం: కాదు, strings immutable. replace(), upper() లేదా slicing లాంటి operations కొత్త string ను ఇస్తాయి, అసలు string ను మార్చకుండా అలాగే ఉంచుతాయి. Text ను సమర్థవంతంగా (efficiently) తయారుచేయడానికి, ముక్కలను ఒక list లో సేకరించి ''.join() వాడండి.

Run చేయడానికి:  python A4_B8_are_strings_mutable.py

ఆశించిన output (Expected output):
    Error: 'str' object does not support item assignment
    python Python
    ['a', 'b ', 'c']
    2026-12-09
"""

s = "python"
try:
    s[0] = "P"
except TypeError as err:
    print("Error:", err)

print(s, s.capitalize())                  # అసలు string మారదు
print(" a,b ,c ".strip().split(","))
print("-".join(["2026", "12", "09"]))
