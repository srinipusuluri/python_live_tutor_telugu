"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 107: డిపెండెన్సీ ఇంజెక్షన్ (Dependency Injection)

Dependency injection అంటే ఒక class కు అవసరమైన objects ను అది లోపల తనే తయారుచేసుకోకుండా, బయటి నుంచి దానికి ఇవ్వడం. దీంతో కోడ్ flexible గా ఉంటుంది, test చేయడం సులభమవుతుంది, ఎందుకంటే నిజమైనదానికి బదులు fake version ను ఇవ్వవచ్చు.

ఉదాహరణకు, test చేసేటప్పుడు నిజమైన email పంపకుండా FakeSender ను ఇస్తాం.

Run చేయడానికి:  python 12E_11_dependency_injection.py

ఆశించిన output (Expected output):
    Email to ana@example.com: Order confirmed
    [test] ana@example.com: Order confirmed
"""

class EmailSender:
    def send(self, to, text):
        return f"Email to {to}: {text}"

class FakeSender:                             # testing కోసం
    def send(self, to, text):
        return f"[test] {to}: {text}"

class OrderService:
    def __init__(self, sender):               # dependency బయటి నుంచి ఇవ్వబడుతుంది (inject)
        self.sender = sender
    def place_order(self, user):
        return self.sender.send(user, "Order confirmed")

print(OrderService(EmailSender()).place_order("ana@example.com"))
print(OrderService(FakeSender()).place_order("ana@example.com"))
