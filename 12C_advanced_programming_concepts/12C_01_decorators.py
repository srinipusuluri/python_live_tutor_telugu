"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 77: డెకరేటర్లు (Decorators)

Decorator ఒక function code ను మార్చకుండా, దాని చుట్టూ చుట్టి (wrap చేసి) కొత్త ప్రవర్తనను కలుపుతుంది. @name syntax, function define అయినప్పుడే decorator ను apply చేస్తుంది.

ఉదాహరణకు, gift పైన wrapping paper చుట్టినట్టు: లోపలి gift మారదు, కానీ పైన కొత్తది కలుస్తుంది.

Run చేయడానికి:  python 12C_01_decorators.py

ఆశించిన output (Expected output):
    Calling add(2, 3)
    Returned 5
    add
"""

from functools import wraps

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"Returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(2, 3)
print(add.__name__)    # wraps వల్ల ఇంకా "add" గానే ఉంది
