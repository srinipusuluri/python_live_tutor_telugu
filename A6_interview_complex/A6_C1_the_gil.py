"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 171: C1. GIL (Global Interpreter Lock)

❓ Interview ప్రశ్న: GIL అంటే ఏమిటి, అది threads ను ఎలా ప్రభావితం చేస్తుంది?

✅ సమాధానం: CPython లో Global Interpreter Lock ఒక్కసారికి ఒకే thread ను Python bytecode run చేయనిస్తుంది. I/O-bound పనులకు (network లేదా disk కోసం ఎదురుచూసే పనులు) threads ఇంకా ఉపయోగపడతాయి, ఎందుకంటే ఎదురుచూసే సమయంలో lock వదిలేయబడుతుంది. కానీ CPU-bound పనులను (ఎక్కువ లెక్కలు చేసే పనులు) అవి వేగవంతం చేయవు. CPU ఎక్కువ వాడే పనులకు multiprocessing లేదా NumPy లాంటి native libraries వాడండి; చాలా connections కోసం asyncio వాడండి.

Run చేయడానికి:  python A6_C1_the_gil.py

ఆశించిన output (Expected output):
                  io -> threads or asyncio
                 cpu -> multiprocessing
    many-connections -> asyncio
    [2, 4, 6]
"""

from concurrent.futures import ThreadPoolExecutor

def choose(task):
    return {
        "io": "threads or asyncio",
        "cpu": "multiprocessing",
        "many-connections": "asyncio",
    }[task]

for task in ("io", "cpu", "many-connections"):
    print(f"{task:>16} -> {choose(task)}")

def fake_io(n):
    return n * 2

try:
    with ThreadPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(fake_io, [1, 2, 3])))
except RuntimeError:                      # browsers లో threads మొదలుపెట్టలేం
    print([fake_io(n) for n in [1, 2, 3]])
