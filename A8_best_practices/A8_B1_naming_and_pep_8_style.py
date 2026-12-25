"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 191: B1. పేర్లు, PEP 8 style

✅ మంచి పద్ధతి: Python అధికారిక style guide అయిన PEP 8 ను పాటించండి.

• variables, functions కు snake_case
• classes కు PascalCase
• constants కు UPPER_CASE
• ప్రతి indent కు 4 spaces
• విలువ అర్థం ఏమిటో చెప్పే పేర్లు

❌ ఇలా చేయకండి: d, x1, lst2 లాంటి చిన్న, అర్థం కాని పేర్లు పెట్టకండి. Code ను రాసే సార్ల కంటే చదివే సార్లు చాలా ఎక్కువ, కాబట్టి అది సులభంగా చదవగలిగేలా ఉండాలి.

Run చేయడానికి:  python A8_B1_naming_and_pep_8_style.py

ఆశించిన output (Expected output):
    Total: 26.5
    Max attempts: 3
"""

MAX_LOGIN_ATTEMPTS = 3            # constant పేరు: UPPER_CASE

class ShoppingCart:               # class పేరు: PascalCase
    def __init__(self):
        self.items = []           # attribute పేరు: snake_case

    def add_item(self, name, unit_price, quantity=1):   # function పేరు: snake_case
        self.items.append((name, unit_price, quantity))

    def total_price(self):
        return sum(unit_price * quantity for _, unit_price, quantity in self.items)

cart = ShoppingCart()
cart.add_item("notebook", 3.50, quantity=4)
cart.add_item("pen", 1.25, quantity=10)
print("Total:", cart.total_price())
print("Max attempts:", MAX_LOGIN_ATTEMPTS)
