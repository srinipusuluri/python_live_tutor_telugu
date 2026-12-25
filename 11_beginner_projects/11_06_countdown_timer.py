"""Python Zero-to-Practice (తెలుగు) | 11 · ప్రారంభ ప్రాజెక్టులు | పాఠం 58: కౌంట్‌డౌన్ టైమర్ (Countdown Timer)

కొన్ని సెకన్ల నుండి మొదలుపెట్టి సున్నా వరకు వెనక్కి లెక్కపెట్టే ఒక సాధారణ countdown ను తయారుచేద్దాం. ప్రతి update మధ్య time module కొద్దిసేపు ఆగుతుంది (pause).

ఉదాహరణకు, rocket launch ముందు "5, 4, 3, 2, 1" అని లెక్కపెట్టినట్టే.

Run చేయడానికి:  python 11_06_countdown_timer.py

ఆశించిన output (Expected output):
    ఉదాహరణ (Example): Countdown from how many seconds? 3
    3
    2
    1
    Time is up!
"""

# time వల్ల program కొద్దిసేపు ఆగగలుగుతుంది
import time

# Countdown ఎక్కడ నుండి మొదలవ్వాలో అడుగుతుంది
seconds = int(input("Countdown from how many seconds? "))
# Countdown సున్నా కంటే తక్కువ నుండి మొదలవ్వదు
if seconds < 0:
    print("Enter zero or a positive number.")
else:
    # ఇంకా సమయం మిగిలి ఉన్నంత వరకు repeat అవుతుంది
    while seconds > 0:
        # మిగిలిన సెకన్ల సంఖ్యను చూపిస్తుంది
        print(seconds)
        # ఒక సెకను ఆగుతుంది
        time.sleep(1)
        # 1 తీసివేస్తుంది, దాంతో loop చివరకు ఆగిపోతుంది
        seconds -= 1
    # Loop పూర్తయిన తర్వాత ఇది run అవుతుంది
    print("Time is up!")
