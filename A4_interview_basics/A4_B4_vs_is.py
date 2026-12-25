"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 154: B4. == vs is

❓ Interview ప్రశ్న: == కు, is కు తేడా ఏమిటి?

✅ సమాధానం: == values ను పోలుస్తుంది (రెండూ సమానమా?). is identity ను పోలుస్తుంది (memory లో రెండూ సరిగ్గా ఒకే object ఆ?). Values కోసం == వాడండి, None check కోసం is వాడండి, ఉదాహరణకు x is None.

Run చేయడానికి:  python A4_B4_vs_is.py

ఆశించిన output (Expected output):
    True
    False
    True
    True
    True
"""

a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)      # True: ఒకే values
print(a is b)      # False: రెండు వేర్వేరు lists
print(a is c)      # True: ఒకే object

value = None
print(value is None)
print(id(a) == id(c))
