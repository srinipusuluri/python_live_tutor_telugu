"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 195: B5. Mutable default arguments వద్దు

✅ మంచి పద్ధతి: list, dict లేదా set ను default argument విలువగా ఎప్పుడూ వాడకండి. Python ఆ default ను ఒక్కసారి మాత్రమే, function ను define చేసినప్పుడే తయారు చేస్తుంది, కాబట్టి ప్రతి call అదే object ను పంచుకుంటుంది.

Default గా None వాడండి, function లోపల కొత్త object ను తయారు చేయండి.

Run చేయడానికి:  python A8_B5_avoid_mutable_default_arguments.py

ఆశించిన output (Expected output):
    ['write']
    ['write', 'test']
    ['write']
    ['test']
"""

def add_task_bad(task, tasks=[]):        # BAD (తప్పు): అన్ని calls పంచుకునే ఒకే list
    tasks.append(task)
    return tasks

print(add_task_bad("write"))
print(add_task_bad("test"))              # ఆశ్చర్యం: ఇందులో ఇంకా "write" ఉంది

def add_task(task, tasks=None):          # GOOD (సరైన పద్ధతి)
    if tasks is None:
        tasks = []                       # ప్రతి call కు ఒక కొత్త list
    tasks.append(task)
    return tasks

print(add_task("write"))
print(add_task("test"))
