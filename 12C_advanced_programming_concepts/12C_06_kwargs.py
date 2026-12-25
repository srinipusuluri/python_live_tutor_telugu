"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 82: **kwargs తో పేరున్న arguments

**kwargs అదనపు keyword arguments ను (పేరుతో ఇచ్చే arguments) ఒక dictionary లోకి సేకరిస్తుంది. దీంతో functions, optional గా ఇచ్చే పేరున్న settings ను తీసుకుని, వాటిని ముందుకు పంపగలవు.

ఉదాహరణకు, build_profile("Ravi", age=16, city="Vijayawada") అని పిలిస్తే age, city రెండూ details అనే dict లోకి వెళ్తాయి.

Run చేయడానికి:  python 12C_06_kwargs.py

ఆశించిన output (Expected output):
    {'name': 'Maya', 'age': 16, 'city': 'Dallas'}
    Connecting to example.com with {'timeout': 5, 'ssl': True}
"""

def build_profile(name, **details):
    profile = {"name": name}
    profile.update(details)
    return profile

print(build_profile("Maya", age=16, city="Dallas"))

def connect(host, **options):
    print("Connecting to", host, "with", options)

settings = {"timeout": 5, "ssl": True}
connect("example.com", **settings)     # ** ఒక dict ను విడదీసి keyword arguments గా పంపుతుంది
