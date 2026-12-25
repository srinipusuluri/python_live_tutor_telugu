"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 177: C7. Closures లో late binding

❓ Interview ప్రశ్న: [lambda: i for i in range(3)] ఎందుకు 2, 2, 2 ఇస్తుంది? దాన్ని ఎలా సరిచేస్తారు?

✅ సమాధానం: closure, variable i ను గుర్తుంచుకుంటుంది, తయారైన సమయంలో దాని విలువను కాదు. loop ముగిసిన తర్వాత, i విలువ 2 గా ఉన్నప్పుడు, మూడు lambdas i ను చదువుతాయి. ప్రస్తుత విలువను default argument గా కట్టేయడం (lambda i=i: i) ద్వారా, లేదా functools.partial లేదా factory function వాడటం ద్వారా దీన్ని సరిచేయండి.

Run చేయడానికి:  python A6_C7_late_binding_in_closures.py

ఆశించిన output (Expected output):
    [2, 2, 2]
    [0, 1, 2]
    [0, 1, 2]
"""

funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])              # [2, 2, 2]

fixed = [lambda i=i: i for i in range(3)]
print([f() for f in fixed])              # [0, 1, 2]

def make(i):                             # factory function కూడా పనిచేస్తుంది
    return lambda: i

print([make(i)() for i in range(3)])
