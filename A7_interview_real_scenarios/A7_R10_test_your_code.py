"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 190: R10. మీ code ను test చేయడం

❓ Interview ప్రశ్న: ఒక function ను ఎలా test చేస్తారు? ఒక simple unit test చూపించండి.

✅ సమాధానం: unittest (Python లోనే ఉంటుంది) లేదా pytest తో చిన్న automated tests రాయండి. సాధారణ cases, edge cases (అంచు సందర్భాలు), ముందే ఊహించిన errors ను test చేయండి, ప్రతి మార్పు తర్వాత వాటిని run చేయండి. Tests code ఎలా ప్రవర్తించాలో రాసి పెడతాయి (document చేస్తాయి), regressions ను (ముందు పనిచేసినది ఇప్పుడు పాడవడం) త్వరగా పట్టుకుంటాయి.

Run చేయడానికి:  python A7_R10_test_your_code.py

ఆశించిన output (Expected output):
    Tests run: 3 | Failures: 0 | All passed: True
"""

import io
import unittest

def apply_discount(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError("percent must be 0-100")
    return round(price * (1 - percent / 100), 2)

class TestDiscount(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(apply_discount(100, 15), 85.0)
    def test_zero_percent(self):
        self.assertEqual(apply_discount(50, 0), 50)
    def test_invalid_percent(self):
        with self.assertRaises(ValueError):
            apply_discount(10, 120)

suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestDiscount)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print("Tests run:", result.testsRun, "| Failures:", len(result.failures), "| All passed:", result.wasSuccessful())
