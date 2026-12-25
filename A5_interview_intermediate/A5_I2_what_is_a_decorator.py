"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 162: I2. Decorator అంటే ఏమిటి?

❓ Interview ప్రశ్న: decorator అంటే ఏమిటి, దాన్ని ఎందుకు వాడతారు?

✅ సమాధానం: decorator అనేది ఒక function ను తీసుకుని, దాన్ని చుట్టి ఉంచే (wrap చేసే) కొత్త function ను తిరిగి ఇచ్చే function. అసలు కోడ్ ను మార్చకుండానే logging, timing, caching, access checks లాంటి అదనపు పనులను ఇది జోడిస్తుంది. def పైన రాసే @name అనేది f = name(f) కు చిన్న రూపం (shorthand). అసలు function పేరు, docstring అలాగే ఉండాలంటే functools.wraps వాడండి.

Run చేయడానికి:  python A5_I2_what_is_a_decorator.py

ఆశించిన output (Expected output):
    2 greet
"""

from functools import wraps

def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

@count_calls
def greet(name):
    return f"Hi {name}"

greet("Ana")
greet("Bo")
print(greet.calls, greet.__name__)
