"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 109: ప్రొఫైలింగ్, ఆప్టిమైజేషన్ (Profiling and Optimization)

Optimise చేసే ముందు కొలవండి (measure చేయండి). timeit చిన్న కోడ్ ముక్కల సమయాన్ని కొలుస్తుంది, cProfile ఏ functions ఎక్కువ సమయం తీసుకుంటున్నాయో చూపిస్తుంది.

Run చేయడానికి:  python 12E_13_profiling_and_optimization.py

ఆశించిన output (Expected output):
    ఉదాహరణ (మీ computer లో times మారవచ్చు):
    loop: 0.085s  comprehension: 0.052s
    fib calls: 1973
"""

import timeit, cProfile, pstats

loop_t = timeit.timeit("r = []\nfor x in range(1000): r.append(x * 2)", number=2000)
comp_t = timeit.timeit("[x * 2 for x in range(1000)]", number=2000)
print(f"loop: {loop_t:.3f}s  comprehension: {comp_t:.3f}s")

def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

profiler = cProfile.Profile()
profiler.enable()
fib(15)
profiler.disable()
stats = pstats.Stats(profiler)
print("fib calls:", stats.stats[next(k for k in stats.stats if k[2] == "fib")][1])
