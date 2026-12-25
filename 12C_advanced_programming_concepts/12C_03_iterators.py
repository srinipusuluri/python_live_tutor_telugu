"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 79: ఇటరేటర్లు (Iterators)

Iterator అంటే __iter__, __next__ అనే రెండు methods ఉన్న ఒక object. ఏ iterable (list, string లాంటివి) నుంచైనా iter() ఒక iterator ను తయారు చేస్తుంది. next() ప్రతిసారీ తర్వాతి విలువను తెస్తుంది. విలువలు అయిపోయినప్పుడు StopIteration అనే exception వస్తుంది.

ఉదాహరణకు, బ్యాంకులో టోకెన్ నంబర్లు పిలిచే వ్యక్తి లాగా: ప్రతిసారీ తర్వాతి నంబర్ పిలుస్తారు, ఇప్పటివరకు ఎక్కడి వరకు వచ్చారో గుర్తుంచుకుంటారు.

Run చేయడానికి:  python 12C_03_iterators.py

ఆశించిన output (Expected output):
    a b c
    No more items
    [3, 2, 1]
"""

it = iter(["a", "b", "c"])
print(next(it), next(it), next(it))
try:
    next(it)
except StopIteration:
    print("No more items")

class Countdown:                      # మనమే తయారు చేసిన (custom) iterator
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

print(list(Countdown(3)))
