"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 193: B3. Files, resources కోసం with వాడండి

✅ మంచి పద్ధతి: files, network connections, locks ను with statement తో తెరవండి. మధ్యలో error వచ్చినా సరే, ఆ resource ఆటోమేటిక్‌గా close అవుతుంది.

❌ ఇలా చేయకండి: close() లేకుండా open() వాడకండి. Close చేయడం మర్చిపోయిన files resources ను వృథా చేస్తాయి (leak), save కాని data పోవచ్చు.

Run చేయడానికి:  python A8_B3_use_with_for_files_and_resources.py

ఆశించిన output (Expected output):
    read: first line
    read: second line
    File closed? True
    start cleanup
    working...
    end cleanup
"""

from contextlib import contextmanager

# 1. Files: block చివర్లో ఆటోమేటిక్‌గా close అవుతాయి
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("first line\nsecond line\n")

with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print("read:", line.strip())
print("File closed?", file.closed)

# 2. మీ సొంత context manager
@contextmanager
def step(name):
    print("start", name)
    try:
        yield
    finally:                         # block fail అయినా ఇది run అవుతుంది
        print("end", name)

with step("cleanup"):
    print("working...")
