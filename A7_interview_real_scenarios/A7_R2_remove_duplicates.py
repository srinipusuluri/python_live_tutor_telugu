"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 182: R2. Duplicates తీసేయడం

❓ Interview ప్రశ్న: అసలు వరుస (order) మారకుండా list నుండి duplicates ను ఎలా తీసేస్తారు?

✅ సమాధానం: మామూలు set() duplicates ను తీసేస్తుంది కానీ వరుసను పోగొడుతుంది. dictionaries చేర్చిన వరుసను (insertion order) గుర్తుంచుకుంటాయి కాబట్టి, dict.fromkeys(items) duplicates ను తీసేస్తూ, ప్రతి item మొదటిసారి వచ్చిన దాన్ని అలాగే ఉంచుతుంది. 'seen' set తో loop రాయడం స్పష్టమైన ప్రత్యామ్నాయం; key function సహాయంతో unhashable keys కి కూడా పనిచేస్తుంది.

Run చేయడానికి:  python A7_R2_remove_duplicates.py

ఆశించిన output (Expected output):
    ['b', 'a', 'c']
    ['b', 'a', 'c']
    True
"""

items = ["b", "a", "b", "c", "a"]

print(list(dict.fromkeys(items)))

seen = set()
result = []
for item in items:
    if item not in seen:
        seen.add(item)
        result.append(item)
print(result)
print(set(items) == set(result))
