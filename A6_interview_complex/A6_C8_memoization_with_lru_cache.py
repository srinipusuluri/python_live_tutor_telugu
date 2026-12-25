"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 178: C8. lru_cache తో Memoization

❓ Interview ప్రశ్న: Fibonacci లాంటి recursive function ను ఎలా వేగవంతం చేస్తారు?

✅ సమాధానం: memoization వాడండి: ఇంతకు ముందు calls ఫలితాలను దాచిపెడితే, ప్రతి input ఒక్కసారి మాత్రమే లెక్కించబడుతుంది. functools.lru_cache ఒక్క decorator తో ఇది చేస్తుంది, exponential-time recursive Fibonacci ని linear time కి మారుస్తుంది. cache చేసే arguments hashable గా ఉండాలి.

Run చేయడానికి:  python A6_C8_memoization_with_lru_cache.py

ఆశించిన output (Expected output):
    12586269025
    CacheInfo(hits=48, misses=51, maxsize=None, currsize=51)
"""

from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(50))
print(fib.cache_info())
