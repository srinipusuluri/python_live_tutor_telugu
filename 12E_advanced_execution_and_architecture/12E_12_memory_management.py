"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 108: మెమరీ నిర్వహణ (Memory Management)

ఒక object ను ఏదీ refer చేయనప్పుడు Python దాన్ని ఆటోమేటిక్‌గా free చేస్తుంది (దీన్ని reference counting అంటారు). Garbage collector reference cycles (ఒకదాన్ని ఒకటి refer చేసుకునే objects) ను కూడా శుభ్రం చేస్తుంది. Variables అనేవి references, కాబట్టి రెండు పేర్లు ఒకే object ను చూపించవచ్చు.

ఉదాహరణకు, ఒకే వ్యక్తిని ఇంట్లో "Ravi" అని, office లో "Ravi Kumar garu" అని పిలవవచ్చు. పేర్లు రెండు, మనిషి ఒక్కరే.

Run చేయడానికి:  python 12E_12_memory_management.py

ఆశించిన output (Expected output):
    [1, 2, 3, 4] True
    [1, 2, 3, 4] [1, 2, 3, 4, 5]
    True
    True
"""

import gc, weakref, copy

a = [1, 2, 3]
b = a                    # ఒకే object, రెండు పేర్లు
b.append(4)
print(a, a is b)

c = copy.deepcopy(a)     # పూర్తిగా వేరే (independent) copy
c.append(5)
print(a, c)

class Node:
    pass

n = Node()
ref = weakref.ref(n)     # n ను బతికి (alive గా) ఉంచని ఒక reference
print(ref() is n)
del n                    # చివరి strong reference తీసేస్తుంది
gc.collect()
print(ref() is None)
