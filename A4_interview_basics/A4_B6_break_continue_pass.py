"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) | పాఠం 156: B6. break, continue, pass

❓ Interview ప్రశ్న: break, continue, pass ఏం చేస్తాయి?

✅ సమాధానం: break దగ్గరలోని loop నుంచి వెంటనే బయటకు వస్తుంది. continue ప్రస్తుత iteration లో మిగిలిన భాగాన్ని వదిలేసి తర్వాతి iteration కు వెళ్తుంది. pass ఏమీ చేయదు; Python కు ఒక statement అవసరమైన చోట అది ఒక placeholder. Loop కు ఉండే else block, loop break తగలకుండా పూర్తయితేనే run అవుతుంది.

Run చేయడానికి:  python A4_B6_break_continue_pass.py

ఆశించిన output (Expected output):
    1
    3
    4
    loop finished without break
"""

for n in range(1, 8):
    if n == 2:
        continue          # 2 ను వదిలేస్తుంది
    if n == 5:
        break             # 5 దగ్గర loop ను ఆపుతుంది
    if n == 3:
        pass              # placeholder: ఏమీ జరగదు
    print(n)

for n in range(3):
    if n == 10:
        break
else:
    print("loop finished without break")
