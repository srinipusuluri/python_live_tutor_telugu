"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 164: I4. Iterable, iterator, generator తేడా

❓ Interview ప్రశ్న: iterable, iterator, generator మధ్య తేడా ఏమిటి?

✅ సమాధానం: iterable నుండి iterator ను తయారు చేయవచ్చు (దానికి __iter__ ఉంటుంది), ఉదాహరణకు list. iterator తాను ఎక్కడ ఉందో గుర్తుంచుకుంటుంది, StopIteration వచ్చే వరకూ __next__ తో ఒక్కో item ఇస్తుంది. generator అనేది yield వాడి iterator ను సులభంగా రాసే పద్ధతి. iterators, generators ను ఒక్కసారి మాత్రమే వాడగలం.

Run చేయడానికి:  python A5_I4_iterable_iterator_generator.py

ఆశించిన output (Expected output):
    1 2
    True
    [1, 2]
    []
"""

numbers = [1, 2, 3]          # ఇది iterable
it = iter(numbers)           # ఇది iterator
print(next(it), next(it))

def two_values():
    yield 1
    yield 2

g = two_values()             # ఇది generator
print(iter(g) is g)          # generator తనకు తానే iterator
print(list(g))
print(list(g))               # అయిపోయింది (exhausted), ఇక ఏమీ రావు
