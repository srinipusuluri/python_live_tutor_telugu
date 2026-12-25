"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 181: R1. చాలా పెద్ద log file ను process చేయడం

❓ Interview ప్రశ్న: 20 GB log file లో errors ను లెక్కించాలి. memory అయిపోకుండా ఎలా చేస్తారు?

✅ సమాధానం: read() లేదా readlines() తో మొత్తం file ను ఎప్పుడూ చదవకండి. file object మీద loop చేయండి, అది ఒక్కసారికి ఒక line చదువుతుంది; filter చేయడానికి generator వాడండి. file ఎంత పెద్దదైనా memory వాడకం తక్కువగానే ఉంటుంది.

Run చేయడానికి:  python A7_R1_process_a_huge_log_file.py

ఆశించిన output (Expected output):
    2
    ['ERROR db down', 'ERROR timeout']
"""

import os
import tempfile

path = os.path.join(tempfile.mkdtemp(), "app.log")
with open(path, "w") as f:
    f.write("INFO start\nERROR db down\nINFO ok\nERROR timeout\n")

def error_lines(file_path):
    with open(file_path) as file:
        for line in file:                    # ఒక్కసారికి ఒక line
            if line.startswith("ERROR"):
                yield line.strip()

errors = list(error_lines(path))
print(len(errors))
print(errors)
