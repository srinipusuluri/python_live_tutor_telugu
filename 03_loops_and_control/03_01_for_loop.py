"""Python Zero-to-Practice (తెలుగు) | 03 · లూప్స్ & నియంత్రణ | పాఠం 09: for లూప్

for loop ఒక sequence (list, string లేదా range లాంటిది) లోని ప్రతి item కీ ఒక block ను repeat చేస్తుంది.

ఏ collection లేదా sequence లోని items ను ఒక్కొక్కటిగా చూడాలో మీకు తెలిసినప్పుడు ఇది బాగా ఉపయోగపడుతుంది. ఉదాహరణకు ఒక పండ్ల list లోని ప్రతి పండు పేరును print చేయడం.

Run చేయడానికి:  python 03_01_for_loop.py

ఆశించిన output (Expected output):
    Fruit: apple
    Fruit: banana
    Fruit: mango
"""

for fruit in ["apple", "banana", "mango"]:  # iterable లోని ప్రతి item కి ఈ block ను repeat చేస్తుంది
    print("Fruit:", fruit)  # ఈ విలువను output లో చూపిస్తుంది
