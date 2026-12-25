"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 84: కాంటెక్స్ట్ మేనేజర్లు (Context Managers)

Context manager ఒక పనికి ముందు ఏర్పాటు (setup) చేస్తుంది, చివర్లో error వచ్చినా సరే తప్పకుండా శుభ్రం (cleanup) చేస్తుంది. with statement దీన్ని వాడుతుంది; దీనికి బాగా తెలిసిన ఉదాహరణ open().

ఉదాహరణకు, with open(...) తో file తెరిస్తే, పని పూర్తయ్యాక మధ్యలో error వచ్చినా ఆ file తనంతట తానే close అవుతుంది.

Run చేయడానికి:  python 12C_08_context_managers.py

ఆశించిన output (Expected output):
    -> start write file
    <- end write file
    hello
"""

from contextlib import contextmanager
import os, tempfile

@contextmanager
def section(name):
    print(f"-> start {name}")
    try:
        yield
    finally:
        print(f"<- end {name}")      # ఎప్పుడూ run అవుతుంది

path = os.path.join(tempfile.gettempdir(), "notes.txt")
with section("write file"):
    with open(path, "w") as f:        # file తనంతట తానే close అవుతుంది
        f.write("hello\n")

with open(path) as f:
    print(f.read().strip())
