"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 185: R5. Flaky call ను మళ్ళీ ప్రయత్నించడం (Retry)

❓ Interview ప్రశ్న: ఒక network call అప్పుడప్పుడు fail అవుతుంది. Exponential backoff తో దాన్ని ఎలా retry చేస్తారు?

✅ సమాధానం: ఆ call ను ఒక decorator లో పెట్టండి. ఆ decorator:

• retry చేయదగ్గ errors ను మాత్రమే catch చేస్తుంది
• ప్రతి failure తర్వాత ఇంకా ఎక్కువసేపు ఆగుతుంది (delay, 2 x delay, 4 x delay...)
• చివరి ప్రయత్నం తర్వాత కూడా fail అయితే error ను మళ్ళీ raise చేస్తుంది

Production లో కొద్దిగా random jitter (చిన్న యాదృచ్ఛిక ఆలస్యం) కలపండి, ఎన్నిసార్లు ప్రయత్నించాలో ఒక గరిష్ఠ సంఖ్య ఎప్పుడూ పెట్టండి.

Run చేయడానికి:  python A7_R5_retry_a_flaky_call.py

ఆశించిన output (Expected output):
    Attempt 1 failed: server busy
    Attempt 2 failed: server busy
    OK
"""

import time
from functools import wraps

def retry(times=3, delay=0.01):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as err:
                    print(f"Attempt {attempt} failed: {err}")
                    if attempt == times:
                        raise
                    time.sleep(delay * 2 ** (attempt - 1))   # exponential backoff (ప్రతిసారి ఆగే సమయం రెట్టింపు అవుతుంది)
        return wrapper
    return decorator

state = {"calls": 0}

@retry(times=3)
def flaky():
    state["calls"] += 1
    if state["calls"] < 3:
        raise ConnectionError("server busy")
    return "OK"

print(flaky())
