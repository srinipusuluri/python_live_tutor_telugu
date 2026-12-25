"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 100: మల్టీథ్రెడింగ్ (Multithreading)

Threads వల్ల చాలా పనులు ఒకేసారి ముందుకు సాగుతాయి. Downloads లాంటి I/O (input/output) కోసం ఎదురుచూసే పనులకు ఇది చాలా బాగా సరిపోతుంది. పంచుకునే (shared) data ను కాపాడటానికి Lock వాడండి.

ఉదాహరణకు, మూడు web pages download చేయాలంటే, ఒకటి పూర్తయ్యే వరకు ఆగకుండా మూడింటినీ ఒకేసారి మొదలుపెట్టవచ్చు.

Run చేయడానికి:  python 12E_04_multithreading.py

ఆశించిన output (Expected output):
    ['page 1 done', 'page 2 done', 'page 3 done']
    [1, 2, 3]
"""

from concurrent.futures import ThreadPoolExecutor
import threading

lock = threading.Lock()
downloaded = []

def fetch(page):                       # ఇది network కోసం ఎదురుచూస్తోందని అనుకుందాం
    with lock:                         # పంచుకునే (shared) list ను కాపాడుతుంది
        downloaded.append(page)
    return f"page {page} done"

try:
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(fetch, [1, 2, 3]))
except RuntimeError:                   # browsers threads ను మొదలుపెట్టలేవు
    results = [fetch(p) for p in [1, 2, 3]]

print(results)
print(sorted(downloaded))
