"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 121: 01. QR కోడ్ తయారీ (QR Code Generator)

URLs నుంచి లేదా text నుంచి QR codes తయారుచేయండి. ఈ program ఏ text నైనా ఒక QR బొమ్మ (image) గా మారుస్తుంది. ఆ బొమ్మను మీరు print చేయవచ్చు లేదా ఇతరులతో share చేయవచ్చు.

Run చేయడానికి:  python A1_01_qr_code_generator.py

ఆశించిన output (Expected output):
    Saved: qr.png
"""

# pip install qrcode pillow
# qrcode అనేది QR codes ను గీసే library
import qrcode

# ఏ text నైనా ఒక QR image file గా మార్చే function
def make_qr(text, filename="qr.png"):
    qr = qrcode.QRCode(version=None, box_size=10, border=4)  # version=None అయితే size ను తనంతట తానే ఎంచుకుంటుంది
    qr.add_data(text)                                        # QR లోకి మార్చాల్సిన URL లేదా text
    qr.make(fit=True)
    # తెలుపు మీద నల్లటి చతురస్రాలుగా గీస్తుంది
    image = qr.make_image(fill_color="black", back_color="white")
    image.save(filename)                                     # PNG file గా save అవుతుంది
    # file పేరును తిరిగి ఇస్తుంది, అప్పుడు దాన్ని print చేయవచ్చు
    return filename

# ఇతరులు scan చేయాల్సిన text
link = "https://srinipusuluri.github.io/python_live_tutor/"
print("Saved:", make_qr(link))


# save చేసిన QR code image ను చూపిస్తుంది (Colab / Jupyter లో పనిచేస్తుంది; వేరే చోట qr.png ను తెరవండి)
try:
    from IPython.display import Image, display
    display(Image('qr.png'))
except ImportError:
    print('Open qr.png to see the QR code.')
