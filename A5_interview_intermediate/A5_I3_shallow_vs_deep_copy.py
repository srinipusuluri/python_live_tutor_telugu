"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 163: I3. Shallow copy vs deep copy

❓ Interview ప్రశ్న: shallow copy కు, deep copy కు తేడా ఏమిటి?

✅ సమాధానం: shallow copy కొత్త బయటి container ను తయారు చేస్తుంది, కానీ లోపలి objects మాత్రం పాతవే వాడుతుంది. deep copy లోపల ఉన్న అన్నిటినీ చివరి వరకూ (recursively) copy చేస్తుంది, కాబట్టి వచ్చే ఫలితం పూర్తిగా స్వతంత్రం. list లోపల lists లాంటి, మార్చగలిగే (mutable) nested data లో ఈ తేడా ముఖ్యం.

Run చేయడానికి:  python A5_I3_shallow_vs_deep_copy.py

ఆశించిన output (Expected output):
    shallow: [1, 2, 99]
    deep:    [1, 2]
"""

import copy

original = [[1, 2], [3]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append(99)
print("shallow:", shallow[0])    # ప్రభావం పడింది: లోపలి list ను పంచుకుంటుంది
print("deep:   ", deep[0])       # స్వతంత్రం, ప్రభావం పడలేదు
