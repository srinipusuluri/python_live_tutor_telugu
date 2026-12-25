"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 155: B5. Dictionary లో లేని keys

❓ Interview ప్రశ్న: dictionary లో ఉండకపోవచ్చు అనిపించే key ను ఎలా handle చేస్తారు?

✅ సమాధానం: KeyError రాకుండా dict.get(key, default) వాడండి. Key లేకపోతే ఒక default ను చేర్చడానికి setdefault() వాడండి. Values ను తనంతట తానే తయారుచేయడానికి collections.defaultdict వాడండి. 'key in dict' తో check చేయవచ్చు, లేదా KeyError ను catch చేయవచ్చు.

Run చేయడానికి:  python A4_B5_missing_dictionary_keys.py

ఆశించిన output (Expected output):
    None 0
    KeyError: 'pear'
    {'apple': 1.2, 'kiwi': 2.5}
    {'a': ['ant', 'ape'], 'b': ['bee']}
"""

from collections import defaultdict

prices = {"apple": 1.2}
print(prices.get("pear"), prices.get("pear", 0))
try:
    prices["pear"]
except KeyError as err:
    print("KeyError:", err)

prices.setdefault("kiwi", 2.5)
print(prices)

groups = defaultdict(list)                 # లేని key -> ఖాళీ list
for word in ["ant", "bee", "ape"]:
    groups[word[0]].append(word)
print(dict(groups))
