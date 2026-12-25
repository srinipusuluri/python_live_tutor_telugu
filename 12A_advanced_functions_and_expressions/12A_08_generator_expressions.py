"""Python Zero-to-Practice (తెలుగు) | 12A · అడ్వాన్స్‌డ్ functions & expressions | పాఠం 67: జనరేటర్ ఎక్స్‌ప్రెషన్స్ (Generator Expressions)

Generator expression చూడటానికి parentheses ( ) తో ఉన్న list comprehension లాగా ఉంటుంది. ఇది అన్ని విలువలను memory లో దాచుకోకుండా, ఒక్కోసారి ఒక్కో విలువను తయారుచేస్తుంది.

Run చేయడానికి:  python 12A_08_generator_expressions.py

ఆశించిన output (Expected output):
    generator
    1 4
    333332833333500000
    True
"""

squares = (x * x for x in range(1, 6))
print(type(squares).__name__)
print(next(squares), next(squares))   # అడిగినప్పుడే విలువలు తయారవుతాయి

# ఆచరణలో: పది లక్షల (million) items ఉన్న list తయారుచేయకుండానే, పది లక్షల squares ను కలుపుతుంది
total = sum(x * x for x in range(1_000_000))
print(total)

print(any(n > 990_000 for n in range(1_000_000)))  # ఒకటి దొరకగానే ఆగిపోతుంది
