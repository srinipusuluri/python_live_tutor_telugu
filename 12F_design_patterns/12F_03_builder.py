"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 112: Builder ప్యాటర్న్

Builder ఒక creational pattern. చాలా arguments ను ఒకేసారి ఇవ్వడానికి బదులు, ఇది ఒక క్లిష్టమైన (complex) object ను step by step తయారుచేస్తుంది.

ఉదాహరణకు, pizza order చేసేటప్పుడు ముందు size, తర్వాత ఒక్కో topping, చివరికి order పూర్తి. Builder కూడా అలాగే పనిచేస్తుంది.

Run చేయడానికి:  python 12F_03_builder.py

ఆశించిన output (Expected output):
    large ['cheese', 'basil']
"""

class Pizza:
    def __init__(self):
        self.size = "medium"
        self.toppings = []

class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def size(self, value):
        self.pizza.size = value
        return self                     # calls ను chain చేయడానికి self ను return చేస్తుంది

    def add(self, topping):
        self.pizza.toppings.append(topping)
        return self

    def build(self):
        return self.pizza               # పూర్తయిన object ను అప్పగిస్తుంది

pizza = PizzaBuilder().size("large").add("cheese").add("basil").build()
print(pizza.size, pizza.toppings)
