"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 113: Adapter ప్యాటర్న్

Adapter ఒక structural pattern. సరిపోని (wrong) interface ఉన్న object ను wrap చేసి (దాని చుట్టూ ఒక పొర వేసి), అది మీ కోడ్ తో పనిచేసేలా చేస్తుంది.

ఉదాహరణకు, విదేశీ plug ను మన socket లో పెట్టడానికి వాడే travel adapter లాంటిది.

Run చేయడానికి:  python 12F_04_adapter.py

ఆశించిన output (Expected output):
    Temperature: 77.0 F
"""

class CelsiusSensor:                    # మనం మార్చలేని, ఇప్పటికే ఉన్న class
    def read_celsius(self):
        return 25.0

class FahrenheitAdapter:                # మన కోడ్ ఆశించే method ను దానికి ఇస్తుంది
    def __init__(self, sensor):
        self.sensor = sensor

    def read_fahrenheit(self):
        return self.sensor.read_celsius() * 9 / 5 + 32

def show(device):                       # మన కోడ్ కు Fahrenheit మాత్రమే అర్థమవుతుంది
    print(f"Temperature: {device.read_fahrenheit()} F")

show(FahrenheitAdapter(CelsiusSensor()))
