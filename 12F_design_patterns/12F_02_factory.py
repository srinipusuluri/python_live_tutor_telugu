"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 111: Factory ప్యాటర్న్

Factory ఒక creational pattern. ఇందులో ఏ class ను తయారుచేయాలో ఒక function లేదా method నిర్ణయిస్తుంది, కాబట్టి పిలిచేవారికి (callers కు) class పేర్లు తెలియాల్సిన అవసరం లేదు.

Run చేయడానికి:  python 12F_02_factory.py

ఆశించిన output (Expected output):
    Email: Class starts at 5
    SMS: Class starts at 5
"""

class Email:
    def send(self, text):
        return f"Email: {text}"

class SMS:
    def send(self, text):
        return f"SMS: {text}"

def create_notifier(kind):              # ఏ class కావాలో factory ఎంచుకుంటుంది
    choices = {"email": Email, "sms": SMS}
    if kind not in choices:
        raise ValueError(f"Unknown notifier: {kind}")
    return choices[kind]()

for kind in ["email", "sms"]:
    print(create_notifier(kind).send("Class starts at 5"))
