"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 165: I5. Mutable default argument సమస్య

❓ Interview ప్రశ్న: def add(item, bucket=[]) లో తప్పు ఏమిటి?

✅ సమాధానం: default విలువలు ప్రతి call కీ కాదు, function define చేసినప్పుడు ఒక్కసారి మాత్రమే తయారవుతాయి. అందుకే list లాంటి mutable default అన్ని calls మధ్య పంచుకోబడుతుంది, పెరుగుతూనే ఉంటుంది. default గా None వాడి, function లోపల కొత్త list తయారు చేయండి.

Run చేయడానికి:  python A5_I5_mutable_default_argument.py

ఆశించిన output (Expected output):
    [1, 2] [1, 2]
    [1] [2]
"""

def bad(item, bucket=[]):
    bucket.append(item)
    return bucket

print(bad(1), bad(2))        # అదే list మళ్ళీ మళ్ళీ వాడబడుతోంది

def good(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(good(1), good(2))
