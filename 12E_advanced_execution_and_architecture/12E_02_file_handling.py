"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 98: ఫైల్ నిర్వహణ (File Handling)

Python text, JSON, CSV, binary files ను చదవగలదు, రాయగలదు. with open(...) వాడండి, అప్పుడు files వాటంతటవే close అవుతాయి. Structured data (ఒక పద్ధతిలో అమర్చిన data) కోసం json, csv modules వాడండి.

Run చేయడానికి:  python 12E_02_file_handling.py

ఆశించిన output (Expected output):
    {'theme': 'dark', 'retries': 3}
    ['Ana', 'Bo']
    b'Hi!'
"""

import json, csv, os, tempfile

folder = tempfile.mkdtemp()

# JSON ఫైల్
json_path = os.path.join(folder, "config.json")
with open(json_path, "w") as f:
    json.dump({"theme": "dark", "retries": 3}, f)
with open(json_path) as f:
    print(json.load(f))

# CSV ఫైల్
csv_path = os.path.join(folder, "scores.csv")
with open(csv_path, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows([{"name": "Ana", "score": 91}, {"name": "Bo", "score": 78}])
with open(csv_path, newline="") as f:
    print([row["name"] for row in csv.DictReader(f)])

# Binary ఫైల్
bin_path = os.path.join(folder, "data.bin")
with open(bin_path, "wb") as f:
    f.write(bytes([72, 105, 33]))
with open(bin_path, "rb") as f:
    print(f.read())
