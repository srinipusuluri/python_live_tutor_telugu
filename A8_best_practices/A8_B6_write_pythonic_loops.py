"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 196: B6. Pythonic loops రాయడం

✅ మంచి పద్ధతి:

• index అవసరమైనప్పుడు enumerate()
• రెండు lists ను కలిపి నడవడానికి zip()
• సాధారణ మార్పుల (transformations) కోసం comprehensions
• పెద్ద data కోసం generators

❌ ఇలా చేయకండి: ఒక built-in ఆ పని చేయగలిగినప్పుడు range(len(items)), చేత్తో పెంచే counters వాడకండి.

Run చేయడానికి:  python A8_B6_write_pythonic_loops.py

ఆశించిన output (Expected output):
    1 Asha
    2 Ben
    3 Chen
    Asha: 88
    Ben: 92
    Chen: 79
    Passed: ['Asha', 'Ben']
    {'Asha': 88, 'Ben': 92, 'Chen': 79}
    Sum of squares: 22449
"""

names = ["Asha", "Ben", "Chen"]
scores = [88, 92, 79]

for position, name in enumerate(names, start=1):      # range(len()) లేకుండానే index వస్తుంది
    print(position, name)

for name, score in zip(names, scores):                # రెండు lists ను కలిపి ఒకేసారి నడుస్తుంది
    print(f"{name}: {score}")

passed = [name for name, score in zip(names, scores) if score >= 80]
print("Passed:", passed)

lookup = {name: score for name, score in zip(names, scores)}
print(lookup)

total_squares = sum(score ** 2 for score in scores)   # generator: తాత్కాలిక list అవసరం లేదు
print("Sum of squares:", total_squares)
