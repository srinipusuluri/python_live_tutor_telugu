"""Python Zero-to-Practice (తెలుగు) | 12C · అడ్వాన్స్‌డ్ programming concepts | పాఠం 78: జనరేటర్లు (Generators)

yield వాడే function generator గా మారుతుంది. అది ప్రతి yield దగ్గర ఆగుతుంది, తర్వాతి request వచ్చినప్పుడు అక్కడి నుండే కొనసాగుతుంది. కాబట్టి చాలా తక్కువ memory తో చాలా పెద్ద లేదా అంతులేని sequences ను తయారుచేయగలదు.

Run చేయడానికి:  python 12C_02_generators.py

ఆశించిన output (Expected output):
    [5, 4, 3, 2, 1]
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    [[1, 2], [3, 4], [5]]
"""

def countdown(n):
    while n > 0:
        yield n
        n -= 1

print(list(countdown(5)))

def fibonacci():                 # అంతులేని sequence
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

from itertools import islice
print(list(islice(fibonacci(), 10)))     # మొదటి 10 మాత్రమే తీసుకుంటుంది

def read_in_batches(items, size):        # ఆచరణలో: batch processing (items ను కొన్ని కొన్నిగా విడదీసి process చేయడం)
    for i in range(0, len(items), size):
        yield items[i:i + size]

print(list(read_in_batches([1, 2, 3, 4, 5], 2)))
