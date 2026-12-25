"""Python Zero-to-Practice (తెలుగు) | 12B · అడ్వాన్స్‌డ్ strings & formatting | పాఠం 74: రివర్స్ & స్టెప్ స్లైసింగ్ (Reverse & Step Slicing)

Slicing [start:stop:step] ను వాడుతుంది. Step -1 అయితే వెనక్కి నడుస్తుంది, కాబట్టి text[::-1] ఒక sequence ను తిరగేస్తుంది (reverse).

Run చేయడానికి:  python 12B_05_reverse_and_step_slicing.py

ఆశించిన output (Expected output):
    nohtyP
    Pto
    yth
    True
    [5, 3, 1]
"""

text = "Python"
print(text[::-1])       # తిరగేయడం (reverse)
print(text[::2])        # ప్రతి రెండో అక్షరం
print(text[1:4])        # index 1 నుండి 4 వరకు (4 కలపకుండా)

def is_palindrome(word):
    clean = word.lower().replace(" ", "")
    return clean == clean[::-1]

print(is_palindrome("Never odd or even"))
print([1, 2, 3, 4, 5][::-2])
