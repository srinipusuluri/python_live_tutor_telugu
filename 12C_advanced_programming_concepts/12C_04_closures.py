"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 80: క్లోజర్లు (Closures)

Closure అంటే ఒక inner function (లోపలి function). దాన్ని తయారు చేసిన బయటి function పని పూర్తయిపోయిన తర్వాత కూడా, ఆ బయటి function లోని variables ను అది గుర్తుంచుకుంటుంది.

కోడ్‌లో make_counter() రెండుసార్లు పిలిస్తే c1, c2 అనే రెండు counters వస్తాయి. ఒక్కోటి తన సొంత count ను విడిగా గుర్తుంచుకుంటుంది.

Run చేయడానికి:  python 12C_04_closures.py

ఆశించిన output (Expected output):
    1 2 3
    1
    21
"""

def make_counter():
    count = 0
    def counter():
        nonlocal count          # గుర్తుంచుకున్న variable ను మారుస్తుంది
        count += 1
        return count
    return counter

c1, c2 = make_counter(), make_counter()
print(c1(), c1(), c1())     # c1 తన సొంత state ను ఉంచుకుంటుంది
print(c2())                 # c2 మొదటి నుంచి మళ్ళీ మొదలవుతుంది

def multiplier(factor):
    return lambda x: x * factor

triple = multiplier(3)
print(triple(7))
