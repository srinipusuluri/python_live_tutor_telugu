"""Python Zero-to-Practice (తెలుగు) | 12B · అడ్వాన్స్‌డ్ strings & formatting | పాఠం 72: రా స్ట్రింగ్స్ (Raw Strings)

Raw string r తో మొదలవుతుంది, backslashes (\\) ను మామూలు characters లాగానే చూస్తుంది. Windows paths కి, regular expressions కి ఇది సరైనది.

Run చేయడానికి:  python 12B_03_raw_strings.py

ఆశించిన output (Expected output):
    10 12
    C:\new\table
    ['42', '7']
"""

normal = "C:\new\table"      # \n మరియు \t ప్రత్యేక characters గా మారిపోతాయి!
raw = r"C:\new\table"        # backslashes type చేసినట్టే ఉంటాయి
print(len(normal), len(raw))
print(raw)

import re
print(re.findall(r"\d+", "Room 42, floor 7"))   # raw string \d ను మార్చకుండా అలాగే ఉంచుతుంది
