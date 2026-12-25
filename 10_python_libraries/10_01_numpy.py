"""Python Zero-to-Practice (తెలుగు) | 10 · Python లైబ్రరీలు | పాఠం 47: NumPy లైబ్రరీ

NumPy సంఖ్యలతో చేసే లెక్కల (numerical computing) కోసం పునాది లాంటి library. దీని ndarray ఒకటి కంటే ఎక్కువ dimensions ఉన్న (multi-dimensional) arrays ను నిల్వ చేస్తుంది, వేగంగా జరిగే vectorized operations (మొత్తం array మీద ఒకేసారి పని) కు support ఇస్తుంది. ఈ ఉదాహరణ ఎక్కువగా వాడే పది functions చూపిస్తుంది.

Run చేయడానికి:  python 10_01_numpy.py

ఆశించిన output (Expected output):
    [10 20 30 40]
    [0 2 4 6 8]
    [0. 0. 0.]
    [0.   0.25 0.5  0.75 1.  ]
    [[10 20]
     [30 40]]
    Sum: 100
    Mean: 25.0
    Max: 40
    Where > 15: (array([1, 2, 3]),)
    [10 20 30 40 50]
"""

import numpy as np

a = np.array([10, 20, 30, 40])             # 1. array(): ఒక array తయారుచేస్తుంది
print(a)
print(np.arange(0, 10, 2))                 # 2. arange(): ఒకే step తేడాతో సంఖ్యలు
print(np.zeros(3))                         # 3. zeros(): అన్నీ సున్నాలతో array
print(np.linspace(0, 1, 5))                # 4. linspace(): సమాన దూరంలో ఉన్న విలువలు
print(a.reshape(2, 2))                     # 5. reshape(): shape ను మారుస్తుంది
print("Sum:", np.sum(a))                   # 6. sum(): అన్నింటినీ కూడుతుంది
print("Mean:", np.mean(a))                 # 7. mean(): సగటు (average)
print("Max:", np.max(a))                   # 8. max(): అతి పెద్ద విలువ
print("Where > 15:", np.where(a > 15))     # 9. where(): షరతుకు సరిపోయే స్థానాలు (positions)
print(np.concatenate([a, np.array([50])])) # 10. concatenate(): arrays ను కలుపుతుంది
