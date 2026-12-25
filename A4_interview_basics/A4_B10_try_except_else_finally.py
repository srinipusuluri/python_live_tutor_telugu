"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 160: B10. try / except / else / finally

❓ Interview ప్రశ్న: try, except, else, finally ను వివరించండి.

✅ సమాధానం: try లో error రావచ్చు అనిపించే risky code ఉంటుంది. except సరిపోయే error ను handle చేస్తుంది. else ఏ exception రాకపోతేనే run అవుతుంది. finally error వచ్చినా రాకపోయినా ఎప్పుడూ run అవుతుంది, అందుకే cleanup కు అది సరైనది.

Run చేయడానికి:  python A4_B10_try_except_else_finally.py

ఆశించిన output (Expected output):
    Success
    Done
    5.0
    Cannot divide by zero
    Done
    None
"""

def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    else:
        print("Success")
        return result
    finally:
        print("Done")

print(divide(10, 2))
print(divide(1, 0))
