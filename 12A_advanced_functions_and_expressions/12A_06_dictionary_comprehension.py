"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 65: డిక్షనరీ కాంప్రహెన్షన్ (Dictionary Comprehension)

Dictionary comprehension ఒక iterable నుండి dict ను తయారుచేస్తుంది: {key: value for item in iterable}.

Run చేయడానికి:  python 12A_06_dictionary_comprehension.py

ఆశించిన output (Expected output):
    {1: 1, 2: 4, 3: 9, 4: 16}
    {'python': 6, 'code': 4, 'ai': 2}
    {'apple': 5, 'kiwi': 12}
    {1: 'a', 2: 'b'}
"""

nums = [1, 2, 3, 4]
print({x: x * x for x in nums})

words = ["python", "code", "ai"]
print({w: len(w) for w in words})

stock = {"apple": 5, "pear": 0, "kiwi": 12}
print({item: qty for item, qty in stock.items() if qty > 0})  # stock లో ఉన్నవి మాత్రమే

print({v: k for k, v in {"a": 1, "b": 2}.items()})            # dict ను తిరగేస్తుంది (keys, values స్థానాలు మారుతాయి)
