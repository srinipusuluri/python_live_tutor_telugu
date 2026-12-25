"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 68: రికర్సివ్ ఫంక్షన్లు (Recursive Functions)

Recursive function ఒక చిన్న సమస్య మీద తనను తానే call చేసుకుంటుంది. Recursion ను ఆపడానికి దానికి ఒక base case (ఆపే షరతు) అవసరం.

ఉదాహరణకు, factorial(5) = 5 * factorial(4), factorial(4) = 4 * factorial(3), ఇలా n 1 కి చేరే వరకు వెళ్తుంది. అక్కడ base case 1 ను return చేస్తుంది.

Run చేయడానికి:  python 12A_09_recursive_functions.py

ఆశించిన output (Expected output):
    120
    20
    [1, 2, 3, 4, 5]
"""

def factorial(n):
    if n <= 1:                 # base case (ఇక్కడ recursion ఆగుతుంది)
        return 1
    return n * factorial(n - 1)

print(factorial(5))

def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

print(sum_digits(2468))

def flatten(items):             # ఆచరణలో: లోపల lists ఉన్న (nested) list ను ఒకే flat list గా మారుస్తుంది
    out = []
    for item in items:
        out.extend(flatten(item) if isinstance(item, list) else [item])
    return out

print(flatten([1, [2, [3, 4]], 5]))
