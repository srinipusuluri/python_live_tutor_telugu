"""Python Zero-to-Practice (తెలుగు) | 03 · లూప్స్ & నియంత్రణ | పాఠం 14: range() ఫంక్షన్

range() పూర్ణ సంఖ్యల iterable sequence ను తయారుచేస్తుంది. దీన్ని ఎక్కువగా for తో కలిపి వాడతారు.

• range(stop)
• range(start, stop)
• range(start, stop, step)

ఈ రూపాలతో sequence ను నియంత్రించవచ్చు. stop విలువ sequence లో చేరదు. for loop లో, loop ఎన్ని సార్లు run అవ్వాలో, ప్రతిసారీ ఏ సంఖ్య రావాలో range() నిర్ణయిస్తుంది.

Run చేయడానికి:  python 03_06_range.py

ఆశించిన output (Expected output):
    [0, 1, 2, 3, 4]
    [2, 3, 4, 5]
    [10, 8, 6, 4, 2]
    0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 
    1 squared is 1
    2 squared is 4
    3 squared is 9
    4 squared is 16
    5 squared is 25
    0 3 6 9 12 
"""

print(list(range(5)))  # ఈ విలువను output లో చూపిస్తుంది
print(list(range(2, 6)))  # ఈ విలువను output లో చూపిస్తుంది
print(list(range(10, 0, -2)))  # ఈ విలువను output లో చూపిస్తుంది

# for loop లో range() వాడటం
for i in range(15):  # i కి 0, 1, 2 ... 14 వస్తాయి (15 చేరదు)
    print(i, end=" ")  # అదే లైన్‌లో ఉంటుంది
print()  # కొత్త లైన్‌కు వెళ్తుంది

for i in range(1, 6):  # 1 నుండి మొదలై, 6 కి ముందు ఆగుతుంది
    print(i, "squared is", i * i)

for i in range(0, 15, 3):  # 3 చొప్పున లెక్కిస్తుంది
    print(i, end=" ")
print()
