"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 64: లిస్ట్ కాంప్రహెన్షన్ (List Comprehension)

List comprehension ఒక list ను ఒకే, చదవడానికి సులువైన line లో తయారుచేస్తుంది: [expression for item in iterable if condition].

Run చేయడానికి:  python 12A_05_list_comprehension.py

ఆశించిన output (Expected output):
    [1, 4, 9, 16, 25, 36]
    [2, 4, 6]
    ['odd', 'even', 'odd', 'even']
    ['Ana', 'Bob', 'Cy']
"""

nums = [1, 2, 3, 4, 5, 6]
print([x * x for x in nums])                 # వర్గాలు (squares)
print([x for x in nums if x % 2 == 0])       # సరి సంఖ్యలు (even numbers) మాత్రమే
print([("even" if x % 2 == 0 else "odd") for x in nums[:4]])

# ఆచరణలో: user input ను శుభ్రం చేయడం
raw = ["  Ana ", "BOB", " cy"]
print([name.strip().title() for name in raw])
