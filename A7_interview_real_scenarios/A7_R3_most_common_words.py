"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 183: R3. ఎక్కువగా వచ్చే పదాలు (Most common words)

❓ Interview ప్రశ్న: ఒక text లో ఎక్కువసార్లు వచ్చే పదాలను ఎలా కనుక్కుంటారు?

✅ సమాధానం: ముందు text ను ఒకే రూపంలోకి మార్చండి (normalize: lowercase చేసి, పదాలుగా split చేయండి). తర్వాత collections.Counter తో లెక్కపెట్టి, most_common(n) ను call చేయండి. Counter అనేది లెక్కపెట్టడం కోసమే తయారైన ఒక dictionary subclass, ఇది linear time లో పని చేస్తుంది (పదాలు ఎన్ని ఉంటే, సమయం దానికి తగ్గట్టే పెరుగుతుంది).

ఉదాహరణకు, Ravi ఒక వార్తా కథనంలో ఏ పదం ఎక్కువసార్లు వచ్చిందో తెలుసుకోవాలంటే, ఇదే పద్ధతి వాడవచ్చు.

Run చేయడానికి:  python A7_R3_most_common_words.py

ఆశించిన output (Expected output):
    [('the', 3), ('and', 2), ('cat', 1)]
    3 0
"""

from collections import Counter

text = "The cat and the hat and the bat"
words = text.lower().split()
counts = Counter(words)

print(counts.most_common(3))
print(counts["the"], counts["dog"])     # లేని పదాల count 0 గా వస్తుంది
