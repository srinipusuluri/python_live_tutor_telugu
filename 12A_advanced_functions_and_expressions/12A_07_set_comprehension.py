"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 66: సెట్ కాంప్రహెన్షన్ (Set Comprehension)

Set comprehension, list comprehension లాగే పనిచేస్తుంది, కానీ braces { } వాడుతుంది, ప్రత్యేకమైన (unique) విలువలను మాత్రమే ఉంచుతుంది.

Run చేయడానికి:  python 12A_07_set_comprehension.py

ఆశించిన output (Expected output):
    [1, 4, 9]
    ['gmail.com', 'outlook.com', 'yahoo.com']
"""

nums = [1, -1, 2, -2, 3]
print(sorted({x * x for x in nums}))   # -1 మరియు 1 రెండూ 1 నే ఇస్తాయి

emails = ["a@gmail.com", "b@yahoo.com", "c@gmail.com", "d@outlook.com"]
domains = {e.split("@")[1] for e in emails}
print(sorted(domains))
