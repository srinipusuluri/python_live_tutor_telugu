"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 94: @property డెకరేటర్

@property ఒక method ను, brackets () లేకుండా చదివే attribute లాగా మారుస్తుంది. Setter ఉంటే, విలువ ఇచ్చేటప్పుడే (assign చేసేటప్పుడే) దాన్ని check (validate) చేయవచ్చు.

కోడ్‌లో celsius కు -273.15 (absolute zero) కంటే తక్కువ విలువ ఇస్తే, setter దాన్ని తిరస్కరిస్తుంది.

Run చేయడానికి:  python 12D_08_property.py

ఆశించిన output (Expected output):
    77.0
    212.0
    Error: Below absolute zero
"""

class Temperature:                         # validation (check) ఉన్న temperature
    def __init__(self, celsius):           # object తయారైనప్పుడు run అవుతుంది
        self.celsius = celsius             # కింద ఉన్న setter ను వాడుతుంది

    @property                              # attribute లాగా చదవండి
    def celsius(self):                     # getter method
        return self._celsius               # దాచిన విలువను తిరిగి ఇస్తుంది

    @celsius.setter                        # విలువ ఇచ్చినప్పుడు (=) run అవుతుంది
    def celsius(self, value):              # కొత్త విలువను తీసుకుంటుంది
        if value < -273.15:                # absolute zero కంటే చల్లగా ఉందా?
            raise ValueError("Below absolute zero")  # తప్పు విలువను తిరస్కరిస్తుంది
        self._celsius = value              # అసలు attribute లో దాచుకుంటుంది

    @property                              # చదవడానికి మాత్రమే (read-only): setter లేదు
    def fahrenheit(self):                  # అడిగినప్పుడే లెక్కిస్తుంది
        return self._celsius * 9 / 5 + 32  # Celsius ను Fahrenheit గా మారుస్తుంది

t = Temperature(25)                        # 25 డిగ్రీల Celsius తో మొదలు
print(t.fahrenheit)                        # brackets () అవసరం లేదు: 77.0
t.celsius = 100                            # setter ను పిలుస్తుంది
print(t.fahrenheit)                        # మళ్ళీ లెక్కించింది: 212.0
try:                                       # అసాధ్యమైన విలువను ప్రయత్నిస్తుంది
    t.celsius = -500                       # setter దీన్ని తిరస్కరిస్తుంది
except ValueError as err:                  # error ను పట్టుకుంటుంది
    print("Error:", err)                   # message ను చూపిస్తుంది
