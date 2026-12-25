"""Python Zero-to-Practice (తెలుగు) | 03 · లూప్స్ & నియంత్రణ | పాఠం 10: while లూప్

while loop దాని condition True గా ఉన్నంత కాలం repeat అవుతూనే ఉంటుంది.

Loop చివరికి ఆగాలంటే, loop లోపల ఆ condition కి సంబంధించిన విలువను (state) update చేయండి.

Run చేయడానికి:  python 03_02_while_loop.py

ఆశించిన output (Expected output):
    Count: 1
    Count: 2
    Count: 3
"""

count = 1  # count కు ఒక విలువ ఇస్తున్నాం
while count <= 3:  # condition నిజంగా ఉన్నంత వరకు ఈ block ను repeat చేస్తుంది
    print("Count:", count)  # ఈ విలువను output లో చూపిస్తుంది
    count += 1  # ఇప్పటికే ఉన్న variable విలువను update చేస్తుంది
