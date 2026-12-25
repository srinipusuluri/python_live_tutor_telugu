"""Python Zero-to-Practice (తెలుగు) | 08 · ఫైల్స్ & ఎర్రర్లు | పాఠం 36: ఫైల్ తెరవడం (Open a file)

open() ఒక file object ను తయారుచేస్తుంది. దానితో file ను చదవవచ్చు (read) లేదా file లో రాయవచ్చు (write).

with statement వాడటం మంచిది, ఎందుకంటే block పూర్తవగానే అది file ను ఆటోమేటిక్‌గా close చేస్తుంది.

Run చేయడానికి:  python 08_01_open_a_file.py

ఆశించిన output (Expected output):
    Python file practice
"""

with open("class_notes.txt", "w") as file:  # ఒక resource ను తెరిచి వాడుతుంది; పని అయ్యాక ఆటోమేటిక్‌గా close చేస్తుంది
    file.write("Python file practice")  # ఈ పని చేయడానికి ఈ method ను పిలుస్తుంది (call చేస్తుంది)

with open("class_notes.txt", "r") as file:  # ఒక resource ను తెరిచి వాడుతుంది; పని అయ్యాక ఆటోమేటిక్‌గా close చేస్తుంది
    content = file.read()  # content కు ఒక విలువ ఇస్తున్నాం
print(content)  # ఈ విలువను output లో చూపిస్తుంది
