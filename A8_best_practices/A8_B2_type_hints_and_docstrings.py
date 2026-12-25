"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 192: B2. Type hints, docstrings

✅ మంచి పద్ధతి: ప్రతి public function కు type hints, ఒక చిన్న docstring జోడించండి. Function లోకి ఏమి వెళ్తుంది, బయటికి ఏమి వస్తుంది అని hints చదివేవారికీ, tools కీ (mypy, మీ editor) చెబుతాయి; function దేని కోసమో docstring చెబుతుంది.

Run time లో Python hints ను అమలు చేయదు (enforce చేయదు), కానీ code run అవ్వకముందే అవి చాలా bugs ను పట్టుకుంటాయి.

Run చేయడానికి:  python A8_B2_type_hints_and_docstrings.py

ఆశించిన output (Expected output):
    18.0
    Ben
    None
    Return the average of a non-empty list of numbers.
"""

def average(numbers: list[float]) -> float:
    """Return the average of a non-empty list of numbers.

    Raises ValueError if the list is empty.
    """
    if not numbers:
        raise ValueError("numbers must not be empty")
    return sum(numbers) / len(numbers)

def find_user(user_id: int, users: dict[int, str]) -> str | None:
    """Return the user name, or None if the id is unknown."""
    return users.get(user_id)

print(average([4, 8, 15, 16, 23, 42]))
print(find_user(2, {1: "Asha", 2: "Ben"}))
print(find_user(9, {1: "Asha", 2: "Ben"}))
print(average.__doc__.splitlines()[0])
