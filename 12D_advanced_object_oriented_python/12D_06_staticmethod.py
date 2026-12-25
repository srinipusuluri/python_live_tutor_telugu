"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 92: @staticmethod డెకరేటర్

Static method, class యొక్క namespace (పేర్ల పరిధి) కి చెందుతుంది, కానీ దానికి self గానీ cls గానీ రావు. Object అవసరం లేని helper logic కోసం దీన్ని వాడండి.

Run చేయడానికి:  python 12D_06_staticmethod.py

ఆశించిన output (Expected output):
    True
    True
    False
"""

class Validator:               # సంబంధిత helper functions ను ఒకచోట చేర్చుతుంది
    @staticmethod              # self గానీ cls గానీ అవసరం లేదు
    def is_adult(age):         # తనకు ఇచ్చిన విలువను మాత్రమే వాడుతుంది
        return age >= 18       # 18 లేదా అంతకంటే ఎక్కువ అయితే True

    @staticmethod              # మరో static helper
    def is_valid_email(text):  # తనకు వచ్చిన text ను check చేస్తుంది
        return "@" in text and "." in text.split("@")[-1]  # "@" ఉండాలి, దాని తర్వాత ఒక dot (.) ఉండాలి

print(Validator.is_adult(20))  # class మీదే పిలుస్తున్నాం: True
print(Validator.is_valid_email("ana@example.com"))  # సరైన address: True
print(Validator.is_valid_email("not-an-email"))  # "@" గుర్తు లేదు: False
