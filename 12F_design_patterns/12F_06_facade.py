"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 115: Facade ప్యాటర్న్

Facade ఒక structural pattern. చాలా క్లిష్టమైన భాగాల ముందు ఒకే ఒక సులభమైన method ను అందిస్తుంది.

ఉదాహరణకు, online లో order పెట్టినప్పుడు మనం ఒక button నొక్కుతాం. Stock, payment, shipping అన్నీ వెనకాల జరుగుతాయి.

Run చేయడానికి:  python 12F_06_facade.py

ఆశించిన output (Expected output):
    Reserved book
    Charged $20
    Shipped book
"""

class Inventory:
    def reserve(self, item):
        print(f"Reserved {item}")

class Payment:
    def charge(self, amount):
        print(f"Charged ${amount}")

class Shipping:
    def ship(self, item):
        print(f"Shipped {item}")

class OrderFacade:                      # మూడు systems లోకి ఒకే ద్వారం
    def place_order(self, item, amount):
        Inventory().reserve(item)
        Payment().charge(amount)
        Shipping().ship(item)

OrderFacade().place_order("book", 20)
