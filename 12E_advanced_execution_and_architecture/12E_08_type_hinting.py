"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 104: టైప్ హింట్స్ (Type Hinting)

ఒక function ఏ types ను ఆశిస్తుందో, ఏ type ను తిరిగి ఇస్తుందో type hints రాసి చూపిస్తాయి. Run time లో Python వాటిని తప్పనిసరి చేయదు (enforce చేయదు), కానీ editors, mypy లాంటి tools వాటిని వాడి bugs ను ముందుగానే పట్టుకుంటాయి.

Run చేయడానికి:  python 12E_08_type_hinting.py

ఆశించిన output (Expected output):
    90.0
    None
    {'scores': list[int], 'return': <class 'float'>}
    five
"""

def average(scores: list[int]) -> float:
    return sum(scores) / len(scores)

def find_user(users: dict[str, int], name: str) -> int | None:
    return users.get(name)

print(average([80, 90, 100]))
print(find_user({"ana": 1}, "bob"))

print(average.__annotations__)

total: int = 5
total = "five"          # run time లో ఇది అనుమతించబడుతుంది; type checker మాత్రం హెచ్చరిస్తుంది
print(total)
