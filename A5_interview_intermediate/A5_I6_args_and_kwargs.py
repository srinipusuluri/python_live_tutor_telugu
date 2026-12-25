"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 166: I6. *args మరియు **kwargs

❓ Interview ప్రశ్న: *args, **kwargs అంటే ఏమిటి?

✅ సమాధానం: *args అదనపు positional arguments ను ఒక tuple లో సేకరిస్తుంది, **kwargs అదనపు keyword arguments ను ఒక dictionary లో సేకరిస్తుంది. వీటి వల్ల ఒక function ఎన్ని arguments అయినా తీసుకోగలదు, వాటిని ఇంకో function కి పంపగలదు (forward). function ను call చేసే చోట, * మరియు ** ఒక list లేదా dict ను arguments గా విప్పుతాయి (unpack).

Run చేయడానికి:  python A5_I6_args_and_kwargs.py

ఆశించిన output (Expected output):
    calling area with args=(3,) kwargs={'height': 4}
    12
    10
    12
"""

def log_call(func, *args, **kwargs):
    print(f"calling {func.__name__} with args={args} kwargs={kwargs}")
    return func(*args, **kwargs)

def area(width, height=1):
    return width * height

print(log_call(area, 3, height=4))

values = [5, 2]
print(area(*values))                 # list ను arguments గా విప్పుతుంది (unpack)
print(area(**{"width": 6, "height": 2}))
