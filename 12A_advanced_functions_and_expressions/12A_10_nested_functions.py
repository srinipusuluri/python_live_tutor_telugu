"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 69: లోపలి ఫంక్షన్లు (Nested Functions)

ఒక function ను ఇంకో function లోపల define చేయవచ్చు. లోపలి function బయటి function కి మాత్రమే సొంతం (private), బయటి function variables ను అది వాడుకోగలదు.

Run చేయడానికి:  python 12A_10_nested_functions.py

ఆశించిన output (Expected output):
    Pen        1.50
    Book      12.00
    Tax        1.35
"""

def format_receipt(items, tax_rate):
    def line(name, price):                 # ఇక్కడ మాత్రమే వాడే helper
        return f"{name:<8}{price:>7.2f}"

    lines = [line(n, p) for n, p in items]
    subtotal = sum(p for _, p in items)
    lines.append(line("Tax", subtotal * tax_rate))
    return "\n".join(lines)

print(format_receipt([("Pen", 1.5), ("Book", 12.0)], 0.1))
