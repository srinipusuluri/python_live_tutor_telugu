"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 199: B9. సరైన data structure ఎంచుకోవడం

✅ మంచి పద్ధతి: పనికి సరిపోయే structure ను ఎంచుకోండి. ఒక set లేదా dict items ను constant time లో కనుక్కుంటుంది (data ఎంత పెద్దదైనా దాదాపు ఒకే సమయం); list అయితే ప్రతి item ను ఒక్కొక్కటిగా చూడాలి. లెక్కపెట్టడానికి collections.Counter, group చేయడానికి defaultdict, queues కోసం deque వాడండి.

సరైన ఎంపిక చాలాసార్లు code ను చిన్నదిగానూ, వేగంగానూ చేస్తుంది.

Run చేయడానికి:  python A8_B9_choose_the_right_data_structure.py

ఆశించిన output (Expected output):
    True False
    [('to', 2), ('be', 2)]
    {2: ['to', 'be', 'or', 'to', 'be', 'is'], 3: ['not', 'the'], 4: ['that'], 8: ['question']}
    job1 then ['job2', 'job3']
    ['be', 'is', 'not', 'or', 'question', 'that', 'the', 'to']
"""

from collections import Counter, defaultdict, deque

allowed = {"read", "write", "delete"}          # set: ఒక item ఉందో లేదో వేగంగా చెక్ చేస్తుంది
print("write" in allowed, "admin" in allowed)

words = "to be or not to be that is the question".split()
print(Counter(words).most_common(2))           # చేత్తో dict రాయకుండానే లెక్కపెడుతుంది

by_length = defaultdict(list)                  # keys ఉన్నాయో లేదో చెక్ చేయకుండానే group చేస్తుంది
for word in words:
    by_length[len(word)].append(word)
print(dict(by_length))

queue = deque(["job1", "job2", "job3"])        # ఎడమ చివర నుంచి వేగంగా తీసేస్తుంది (pop)
print(queue.popleft(), "then", list(queue))

unique_sorted = sorted(set(words))             # duplicates తీసేసి, తర్వాత sort చేస్తుంది
print(unique_sorted)
