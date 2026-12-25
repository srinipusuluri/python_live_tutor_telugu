"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 127: 07. Image ప్రాసెసింగ్ టూల్ (Image Processing Tool)

Images ను resize, crop చేయండి, వాటికి filters వేయండి. ఈ ఉదాహరణ తనకంటూ ఒక test image తయారుచేసుకుంటుంది, కాబట్టి వెంటనే run చేయవచ్చు. మీ ఫోటోలు వాడాలంటే దాని బదులు Image.open('photo.jpg') పెట్టండి.

Run చేయడానికి:  python A1_07_image_processing_tool.py

ఆశించిన output (Expected output):
    resized (200, 150)
    cropped (200, 150)
    blurred (400, 300)
    gray (400, 300)
"""

# PIL (Pillow library) images ను edit చేస్తుంది
from PIL import Image, ImageFilter, ImageOps

# practice కోసం ఒక సాదా నీలి రంగు బొమ్మ తయారుచేస్తుంది
img = Image.new("RGB", (400, 300), "steelblue")      # లేదా: Image.open("photo.jpg")

# ప్రతి entry అదే బొమ్మకు చేసిన వేరే edit
results = {
    "resized": img.resize((200, 150)),
    "cropped": img.crop((50, 50, 250, 200)),
    "blurred": img.filter(ImageFilter.GaussianBlur(4)),
    "gray": ImageOps.grayscale(img),
}
# ప్రతి version ను save చేసి దాని size చూపిస్తుంది
for name, picture in results.items():
    picture.save(f"{name}.png")
    print(name, picture.size)
