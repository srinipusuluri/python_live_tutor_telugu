"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 175: C5. Garbage collection (memory శుభ్రత)

❓ Interview ప్రశ్న: Python memory ను, garbage collection ను ఎలా నిర్వహిస్తుంది?

✅ సమాధానం: CPython reference counting వాడుతుంది: ఒక object ను ఇంకేదీ సూచించకపోతే (refer చేయకపోతే) వెంటనే అది free అవుతుంది. reference cycles ను (ఒకదాన్నొకటి సూచించుకునే objects) reference counting free చేయలేదు, కాబట్టి cyclic garbage collector అప్పుడప్పుడు run అయ్యి వాటిని కనిపెట్టి free చేస్తుంది. weakref తో ఒక object ను బతికించి ఉంచకుండానే దాన్ని సూచించవచ్చు.

Run చేయడానికి:  python A6_C5_garbage_collection.py

ఆశించిన output (Expected output):
    still alive after del: True
    freed after collect:   True
"""

import gc
import weakref

gc.disable()                     # demo ఊహించినట్టే నడిచేలా చేస్తుంది

class Node:
    def __init__(self):
        self.other = None

a, b = Node(), Node()
a.other, b.other = b, a          # reference cycle (ఒకదాన్నొకటి సూచించుకుంటున్నాయి)
ref = weakref.ref(a)
del a, b

print("still alive after del:", ref() is not None)   # cycle వల్ల అవి ఇంకా బతికే ఉన్నాయి
gc.collect()
print("freed after collect:  ", ref() is None)
gc.enable()
