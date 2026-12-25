"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 188: R8. Rate limiter తయారు చేయడం

❓ Interview ప్రశ్న: ఒక time window లో గరిష్ఠంగా N calls మాత్రమే అనుమతించే ఒక simple rate limiter ను design చేయండి.

✅ సమాధానం: ఇటీవలి calls యొక్క timestamps ను ఒక deque లో ఉంచండి. ప్రతి request వచ్చినప్పుడు, window కంటే పాత timestamps ను తీసేయండి. మిగిలినవి N కంటే తక్కువ ఉంటే, ఆ call ను అనుమతించి దాన్ని నమోదు చేయండి; లేకపోతే తిరస్కరించండి. Clock ను బయటి నుంచి ఇవ్వడం (inject చేయడం) వల్ల దీన్ని test చేయడం సులభం అవుతుంది.

Run చేయడానికి:  python A7_R8_build_a_rate_limiter.py

ఆశించిన output (Expected output):
    t= 0 allowed=True
    t= 1 allowed=True
    t= 2 allowed=False
    t=10 allowed=True
    t=11 allowed=True
"""

from collections import deque

class RateLimiter:
    def __init__(self, max_calls, period, clock):
        self.max_calls, self.period, self.clock = max_calls, period, clock
        self.calls = deque()

    def allow(self):
        now = self.clock()
        while self.calls and now - self.calls[0] >= self.period:
            self.calls.popleft()               # window బయట ఉన్న పాత calls ను మర్చిపోతుంది
        if len(self.calls) < self.max_calls:
            self.calls.append(now)
            return True
        return False

fake_time = [0]
limiter = RateLimiter(max_calls=2, period=10, clock=lambda: fake_time[0])

for t in [0, 1, 2, 10, 11]:
    fake_time[0] = t
    print(f"t={t:>2} allowed={limiter.allow()}")
