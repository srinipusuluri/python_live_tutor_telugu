"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 142: 22. బొమ్మల వర్గీకరణ (Image Classification)

ముందే train చేసిన (pre-trained) vision model సహాయంతో, upload చేసిన బొమ్మల్లో ఉన్న వస్తువులను గుర్తిస్తుంది.

Run చేయడానికి:  python A3_22_image_classification.py

ఆశించిన output (Expected output):
    Example output:
    Egyptian cat: 62.3%
    tabby, tabby cat: 24.8%
    tiger cat: 9.1%
"""

# pip install transformers pillow torch
# transformers ముందే train చేసిన models ను ఇస్తుంది
from transformers import pipeline
from PIL import Image

# వెంటనే వాడగలిగే image classifier తయారుచేద్దాం
classifier = pipeline("image-classification")      # ఒక default pre-trained model ను ఒక్కసారి download చేస్తుంది
# గుర్తించాల్సిన బొమ్మను open చేద్దాం
image = Image.open("cat.jpg")                       # మీ దగ్గర ఉన్న ఏ photo అయినా వాడండి

# ప్రతి అంచనాను, model కి ఎంత నమ్మకం ఉందో దానితో కలిపి print చేద్దాం
for result in classifier(image, top_k=3):          # ఎక్కువ అవకాశం ఉన్న 3 categories
    print(f"{result['label']}: {result['score']:.1%}")
