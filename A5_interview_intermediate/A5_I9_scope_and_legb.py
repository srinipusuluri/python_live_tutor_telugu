"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 169: I9. Scope మరియు LEGB నియమం

❓ Interview ప్రశ్న: variable scope ను, LEGB నియమాన్ని వివరించండి.

✅ సమాధానం: Python పేర్లను ఈ వరుసలో వెతుకుతుంది: Local, Enclosing function (చుట్టూ ఉన్న function), Global (module), Built-in (LEGB). function లోపల ఒక పేరుకు విలువ ఇస్తే, global లేదా nonlocal అని ప్రకటించకపోతే అది local అవుతుంది. globals ను మార్చడం కంటే, విలువలను pass చేసి, ఫలితాలను return చేయడమే మంచిది.

Run చేయడానికి:  python A5_I9_scope_and_legb.py

ఆశించిన output (Expected output):
    changed by inner global
    2
    2
"""

x = "global"

def outer():
    x = "enclosing"
    def inner():
        nonlocal x
        x = "changed by inner"
    inner()
    return x

print(outer(), x)

counter = 0
def bump():
    global counter
    counter += 1

bump()
bump()
print(counter)
print(len([1, 2]))       # len అనేది built-in scope నుండి వస్తుంది
