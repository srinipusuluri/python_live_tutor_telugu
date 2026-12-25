"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 170: I10. sorted() మరియు key functions

❓ Interview ప్రశ్న: మన సొంత నియమం ప్రకారం data ను ఎలా sort చేస్తారు? Python sort stable నా?

✅ సమాధానం: కొత్త sorted list కావాలంటే sorted(iterable, key=function) వాడండి, లేదా ఉన్న list నే అక్కడికక్కడే (in place) sort చేయడానికి list.sort() వాడండి (అది None return చేస్తుంది). దేన్ని పోల్చాలో key function చెబుతుంది. Python sort stable, అంటే సమానమైన keys ఉన్న items తమ అసలు వరుసలోనే ఉంటాయి. అనేక స్థాయిల (multi-level) sorting కోసం tuple key వాడండి.

Run చేయడానికి:  python A5_I10_sorted_and_key_functions.py

ఆశించిన output (Expected output):
    [('Bo', 25), ('Di', 25), ('Ana', 30), ('Cy', 30)]
    [('Ana', 30), ('Cy', 30), ('Bo', 25), ('Di', 25)]
    None [1, 2, 3]
"""

people = [("Ana", 30), ("Bo", 25), ("Cy", 30), ("Di", 25)]

print(sorted(people, key=lambda p: p[1]))               # సమానమైనవి (ties) అసలు వరుసలోనే ఉంటాయి
print(sorted(people, key=lambda p: (-p[1], p[0])))      # ముందు ఎక్కువ వయసు వారు, తర్వాత పేరు ప్రకారం

numbers = [3, 1, 2]
result = numbers.sort()
print(result, numbers)                                   # sort() None ను return చేస్తుంది
