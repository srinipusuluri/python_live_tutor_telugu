"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 161: I1. List comprehension vs generator తేడా

❓ Interview ప్రశ్న: list comprehension కు, generator expression కు తేడా ఏమిటి?

✅ సమాధానం: list comprehension మొత్తం list ను వెంటనే memory లో తయారు చేస్తుంది. generator expression సోమరిగా (lazy) పనిచేస్తుంది: ఒక్కసారికి ఒక విలువ మాత్రమే ఇస్తుంది, చాలా తక్కువ memory వాడుతుంది, కానీ దాన్ని ఒక్కసారి మాత్రమే వాడగలం (consume).

Run చేయడానికి:  python A5_I1_list_comprehension_vs_generator.py

ఆశించిన output (Expected output):
    True
    333328333350000
    0
"""

import sys

numbers = range(100_000)
as_list = [n * n for n in numbers]
as_gen = (n * n for n in numbers)

print(sys.getsizeof(as_list) > sys.getsizeof(as_gen))
print(sum(as_gen))
print(sum(as_gen))        # ఇప్పటికే వాడేశాం (used up) -> 0
