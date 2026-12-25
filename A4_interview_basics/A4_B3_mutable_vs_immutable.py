"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 153: B3. Mutable vs immutable

❓ Interview ప్రశ్న: mutable, immutable types అంటే ఏమిటి? ఉదాహరణలు ఇవ్వండి.

✅ సమాధానం: Mutable objects ను అక్కడికక్కడే (in place) మార్చవచ్చు (list, dict, set). Immutable objects ను మార్చలేం (int, float, str, tuple, frozenset, bool). Immutable value కు assign చేస్తే కొత్త object తయారవుతుంది. Functions కు పంపిన mutable objects ను ఆ function మార్చగలదు.

Run చేయడానికి:  python A4_B3_mutable_vs_immutable.py

ఆశించిన output (Expected output):
    hi hi!
    [1, 2, 3] [1, 2, 3] True
    ['new']
"""

a = "hi"
b = a
b += "!"                  # కొత్త (NEW) string తయారవుతుంది; a మారదు
print(a, b)

x = [1, 2]
y = x                     # ఒకే list, రెండు పేర్లు
y.append(3)
print(x, y, x is y)

def add_item(bucket):
    bucket.append("new")  # పిలిచిన వారి (caller) list ను మారుస్తుంది

data = []
add_item(data)
print(data)
