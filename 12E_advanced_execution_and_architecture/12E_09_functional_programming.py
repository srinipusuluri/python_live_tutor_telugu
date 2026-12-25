"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 105: ఫంక్షనల్ ప్రోగ్రామింగ్ (Functional Programming)

Functional style లో pure functions (ఒకే input కు ఎప్పుడూ ఒకే output, side effects ఉండవు), మార్చలేని (immutable) data, functools.partial లాంటి చిన్న, కలిపి వాడగలిగే (composable) ముక్కలు వాడతారు.

• Pure function: బయటి data ను మార్చదు, కొత్త value ను return చేస్తుంది
• Side effect: function తన బయట ఉన్న దాన్ని మార్చడం

Run చేయడానికి:  python 12E_09_functional_programming.py

ఆశించిన output (Expected output):
    [11.0, 22.0] [10, 20]
    81
    HI
"""

from functools import partial

def add_tax_impure(prices):            # పిలిచినవారి (caller) list ను మార్చేస్తుంది
    for i in range(len(prices)):
        prices[i] = round(prices[i] * 1.1, 2)

def add_tax_pure(prices):              # ఒక కొత్త (NEW) list ను return చేస్తుంది
    return [round(p * 1.1, 2) for p in prices]

original = [10, 20]
print(add_tax_pure(original), original)      # original మారకుండా అలాగే ఉంటుంది

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)           # ఒక argument ను ముందే నింపేస్తుంది
print(square(9))

def compose(f, g):
    return lambda x: f(g(x))

print(compose(str.upper, str.strip)("  hi "))
