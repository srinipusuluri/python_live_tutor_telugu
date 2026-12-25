"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 63: reduce() ఫంక్షన్

functools.reduce రెండు arguments తీసుకునే ఒక function ను మళ్ళీ మళ్ళీ apply చేస్తూ, ఒక iterable లోని అన్ని items ను కలిపి ఒకే విలువగా మారుస్తుంది.

Run చేయడానికి:  python 12A_04_reduce_function.py

ఆశించిన output (Expected output):
    Sum: 15
    Product: 120
    Longest word: python
"""

from functools import reduce

nums = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, nums)
print("Sum:", total)

product = reduce(lambda a, b: a * b, nums)   # 5! = 120
print("Product:", product)

longest = reduce(lambda a, b: a if len(a) >= len(b) else b, ["py", "python", "code"])
print("Longest word:", longest)
