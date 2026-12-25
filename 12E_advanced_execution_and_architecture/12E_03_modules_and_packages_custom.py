"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 99: సొంత మాడ్యూల్స్, ప్యాకేజీలు (Modules and Packages)

Module అంటే ఒక .py file. Package అంటే modules ఉన్న ఒక folder (సాధారణంగా అందులో __init__.py కూడా ఉంటుంది). ఈ ఉదాహరణ అప్పటికప్పుడు (on the fly) ఒక చిన్న package తయారుచేసి, దాని నుంచి import చేస్తుంది.

Run చేయడానికి:  python 12E_03_modules_and_packages_custom.py

ఆశించిన output (Expected output):
    108.0
    shop.prices
"""

import sys, os, tempfile, importlib

folder = tempfile.mkdtemp()
pkg = os.path.join(folder, "shop")
os.makedirs(pkg)
open(os.path.join(pkg, "__init__.py"), "w").close()      # ఈ folder ఒక package అని గుర్తిస్తుంది
with open(os.path.join(pkg, "prices.py"), "w") as f:
    f.write("def with_tax(price, rate=0.08):\n    return round(price * (1 + rate), 2)\n")

sys.path.insert(0, folder)            # కొత్త package ను Python కనుగొనేలా చేస్తుంది
importlib.invalidate_caches()

from shop.prices import with_tax
print(with_tax(100))
print(with_tax.__module__)
