"""Python Zero-to-Practice (తెలుగు) | 12B · అడ్వాన్స్‌డ్ strings & formatting | పాఠం 70: f-స్ట్రింగ్స్ (F-Strings)

f-strings లో, f తో మొదలయ్యే string లోపల {curly braces} మధ్య expressions పెడతాం. Colon (:) తర్వాత formatting ను కూడా నియంత్రించవచ్చు.

Run చేయడానికి:  python 12B_01_f_strings.py

ఆశించిన output (Expected output):
    Hello Maya
    Total: 58.50
    Population: 8,100,000
    left    |   right|
    name='Maya'
"""

name, price, qty = "Maya", 19.5, 3
print(f"Hello {name}")
print(f"Total: {price * qty:.2f}")        # expression + 2 దశాంశ స్థానాలు
print(f"Population: {8_100_000:,}")       # వేల విభాజకం (thousands separator)
print(f"{'left':<8}|{'right':>8}|")        # alignment (ఎడమ / కుడి వైపు సర్దడం)
print(f"{name=}")                         # debug రూపం: name ను, దాని value ను చూపిస్తుంది
