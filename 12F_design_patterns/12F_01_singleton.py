"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 110: Singleton ప్యాటర్న్

Singleton ఒక creational pattern (objects తయారీకి సంబంధించిన pattern). ఒక class కు ఒకే ఒక instance ఉండేలా, దాన్ని మొత్తం program పంచుకునేలా ఇది చూస్తుంది.

Run చేయడానికి:  python 12F_01_singleton.py

ఆశించిన output (Expected output):
    True
    light
"""

class Settings:
    _instance = None                    # దాచి ఉంచిన ఒకే ఒక object

    def __new__(cls):                   # __init__ కంటే ముందే run అయి object ను తయారుచేస్తుంది
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.theme = "dark"
        return cls._instance            # ఎప్పుడూ అదే object ను తిరిగి ఇస్తుంది

a = Settings()
b = Settings()
a.theme = "light"                       # ఒక పేరు ద్వారా దాన్ని మారుస్తున్నాం
print(a is b)                           # రెండు పేర్లూ ఒకే object ను చూపిస్తాయి
print(b.theme)
