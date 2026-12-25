"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 167: I7. Context managers (with)

❓ Interview ప్రశ్న: context manager అంటే ఏమిటి, with statement ఎలా పనిచేస్తుంది?

✅ సమాధానం: context manager ముందు చేయాల్సిన ఏర్పాటు (setup) కోడ్ ను, చివర్లో శుభ్రం చేసే (cleanup) కోడ్ ను నిర్వచిస్తుంది. block మొదలైనప్పుడు with, __enter__ ను call చేస్తుంది; block ముగిసినప్పుడు, మధ్యలో error వచ్చినా సరే, __exit__ ను call చేస్తుంది. __exit__ True return చేస్తే, ఆ exception అణచివేయబడుతుంది (suppress). files, locks, database connections దీని సాధారణ ఉపయోగాలు.

Run చేయడానికి:  python A5_I7_context_managers.py

ఆశించిన output (Expected output):
    open
    working
    close, error: ValueError
    program continues
"""

class Managed:
    def __enter__(self):
        print("open")
        return self
    def __exit__(self, exc_type, exc, traceback):
        print("close, error:", exc_type.__name__ if exc_type else None)
        return True               # True = exception ను మింగేస్తుంది (బయటకు రానివ్వదు)

with Managed():
    print("working")
    raise ValueError("boom")

print("program continues")
