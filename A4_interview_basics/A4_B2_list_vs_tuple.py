"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 152: B2. List vs tuple

❓ Interview ప్రశ్న: list కు, tuple కు తేడా ఏమిటి?

✅ సమాధానం: list mutable (items ను కలపవచ్చు, తీసేయవచ్చు, మార్చవచ్చు); tuple immutable (మార్చలేం). Tuples immutable, hashable (వాటిలోని items hashable అయితే) కాబట్టి, వాటిని dictionary keys గా లేదా set members గా వాడవచ్చు. మారని data కోసం అవి కొంచెం తేలికగా, సురక్షితంగా ఉంటాయి.

Run చేయడానికి:  python A4_B2_list_vs_tuple.py

ఆశించిన output (Expected output):
    [3, 4, 5]
    Tuple error: 'tuple' object does not support item assignment
    Dallas
    List error: unhashable type: 'list'
"""

items = [3, 4]
items.append(5)
print(items)

point = (3, 4)
try:
    point[0] = 9
except TypeError as err:
    print("Tuple error:", err)

places = {(32.7, -96.8): "Dallas"}      # tuple ను dictionary key గా వాడుతుంది
print(places[(32.7, -96.8)])
try:
    {[1, 2]: "x"}                        # list key గా ఉండలేదు
except TypeError as err:
    print("List error:", err)
