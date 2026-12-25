"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 114: Decorator ప్యాటర్న్

Decorator ఒక structural pattern. ఒక function లేదా object కోడ్ ను మార్చకుండానే దానికి కొత్త behavior ను జోడిస్తుంది. దీనికోసం Python లో @ syntax ఉంది.

Run చేయడానికి:  python 12F_05_decorator.py

ఆశించిన output (Expected output):
    Calling add(2, 3)
    Returned 5
"""

from functools import wraps

def log_calls(func):                    # ఒక function ను తీసుకుని, కొత్త function ను return చేస్తుంది
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)  # అసలు (original) function ను run చేస్తుంది
        print(f"Returned {result}")
        return result
    return wrapper

@log_calls                              # ఇది add = log_calls(add) తో సమానం
def add(a, b):
    return a + b

add(2, 3)
