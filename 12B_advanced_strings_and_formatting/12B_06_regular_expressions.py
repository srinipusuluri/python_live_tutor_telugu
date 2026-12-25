"""Python Zero-to-Practice (తెలుగు) | 12B · అడ్వాన్స్‌డ్ strings & formatting | పాఠం 75: రెగ్యులర్ ఎక్స్‌ప్రెషన్స్ (Regular Expressions)

re module text లోని patterns ను వెతుకుతుంది, మారుస్తుంది. re.findall అన్ని matches ను return చేస్తుంది, re.sub వాటిని మారుస్తుంది (replace), groups ఒక match లోని భాగాలను పట్టుకుంటాయి (capture).

Run చేయడానికి:  python 12B_06_regular_expressions.py

ఆశించిన output (Expected output):
    ['ana@example.com', 'bob@test.org']
    ['214-555-0199']
    214 0199
    Card ####
"""

import re

text = "Contact: ana@example.com, bob@test.org | Phone: 214-555-0199"
print(re.findall(r"[\w.]+@[\w.]+\.\w+", text))      # email చిరునామాలు
print(re.findall(r"\d{3}-\d{3}-\d{4}", text))       # phone నంబర్లు

m = re.search(r"(\d{3})-(\d{3})-(\d{4})", text)      # groups (match లోని భాగాలు)
print(m.group(1), m.group(3))

print(re.sub(r"\d", "#", "Card 1234"))                # అంకెలను దాచేస్తుంది (mask)
