"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 120: Template Method ప్యాటర్న్

Template Method ఒక behavioral pattern. ఇందులో parent class steps వరుసను స్థిరంగా నిర్ణయిస్తుంది, child classes వివరాలను నింపుతాయి.

ఉదాహరణకు, ఏ report అయినా పైన heading, మధ్యలో విషయం, చివర ముగింపు. మధ్య భాగం మాత్రమే report ను బట్టి మారుతుంది.

Run చేయడానికి:  python 12F_11_template_method.py

ఆశించిన output (Expected output):
    === Report ===
    Sales: 120 units
    === End ===
    === Report ===
    Staff: 8 people
    === End ===
"""

from abc import ABC, abstractmethod

class Report(ABC):
    def build(self):                    # ఇదే template: steps కు స్థిరమైన వరుస
        print("=== Report ===")
        print(self.body())
        print("=== End ===")

    @abstractmethod
    def body(self):                     # ప్రతి subclass ఈ step ను తప్పకుండా ఇవ్వాలి
        ...

class SalesReport(Report):
    def body(self):
        return "Sales: 120 units"

class StaffReport(Report):
    def body(self):
        return "Staff: 8 people"

SalesReport().build()
StaffReport().build()
