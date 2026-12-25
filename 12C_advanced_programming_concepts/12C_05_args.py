"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 81: *args తో ఎన్నైనా arguments

*args అదనంగా ఇచ్చే ఎన్ని positional arguments నైనా ఒక tuple లోకి సేకరిస్తుంది. దాంతో ఒక function ఎన్ని inputs నైనా తీసుకోగలుగుతుంది.

ఉదాహరణకు, Lakshmi కొన్న వస్తువుల ధరలు రెండు ఉండవచ్చు, పది ఉండవచ్చు; total(*numbers) అన్నింటినీ కలిపి మొత్తం చెబుతుంది.

Run చేయడానికి:  python 12C_05_args.py

ఆశించిన output (Expected output):
    Received: (1, 2, 3)
    6
    Received: ()
    0
    [INFO] Server started
    Received: (4, 5, 6)
    15
"""

def total(*numbers):
    print("Received:", numbers)
    return sum(numbers)

print(total(1, 2, 3))
print(total())

def log(level, *messages):
    print(f"[{level}]", " ".join(messages))

log("INFO", "Server", "started")

values = [4, 5, 6]
print(total(*values))       # star (*) ఒక list ను విడదీసి arguments గా కూడా పంపుతుంది
