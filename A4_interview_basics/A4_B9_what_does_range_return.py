"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 159: B9. range() ఏం ఇస్తుంది?

❓ Interview ప్రశ్న: range() ఏం ఇస్తుంది, అది list ను తయారుచేస్తుందా?

✅ సమాధానం: range() ఒక lazy range object ను ఇస్తుంది, అది అవసరమైనప్పుడు మాత్రమే numbers ను ఇస్తుంది. అందుకే range(10**12) దాదాపు memory వాడదు. ఇది len(), indexing, slicing, membership tests (in) ను support చేస్తుంది. Numbers ను దాచుకోవాల్సి వస్తే list() తో మార్చండి.

Run చేయడానికి:  python A4_B9_what_does_range_return.py

ఆశించిన output (Expected output):
    range(1, 10, 3) [1, 4, 7] 3
    range
    True
    3
    2
    1
"""

r = range(1, 10, 3)
print(r, list(r), len(r))
print(type(range(10**12)).__name__)       # చాలా పెద్దది, కానీ memory వాడదు
print(5 in range(0, 10, 5))
for i in range(3, 0, -1):                 # వెనక్కి లెక్కిస్తుంది (counting down)
    print(i)
