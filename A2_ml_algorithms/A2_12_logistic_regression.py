"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 132: 12. లాజిస్టిక్ రిగ్రెషన్ (Logistic Regression)

Logistic regression అవును లేదా కాదు అనే సమాధానాన్ని అంచనా వేస్తుంది. ఇది input ను 0 నుంచి 1 మధ్య ఉండే ఒక probability (అవకాశం) గా మారుస్తుంది. ఇక్కడ ఆ రోజు temperature ను బట్టి ఒక customer ice cream కొంటారో లేదో అంచనా వేస్తుంది.

Run చేయడానికి:  python A2_12_logistic_regression.py

ఆశించిన output (Expected output):
    Example output:
    55 F -> does not buy (3% chance of buying)
    76 F -> buys (65% chance of buying)
    92 F -> buys (98% chance of buying)
"""

# LOGISTIC REGRESSION: అవును లేదా కాదు అని సమాధానం (customer ice cream కొంటారా?)
from sklearn.linear_model import LogisticRegression

# పాత customers: ఆ రోజు temperature (F లో), వాళ్లు కొన్నారా లేదా
temperature = [[50], [55], [60], [65], [68], [72], [75], [78], [80], [85], [90], [95]]
bought      = [0,    0,    0,    0,    1,    0,    1,    0,    1,    1,    1,    1]   # 0 = కాదు, 1 = అవును

model = LogisticRegression()                       # S ఆకారంలో ఉండే probability curve ను నేర్చుకుంటుంది
model.fit(temperature, bought)                     # బాగా సరిపోయే curve ను కనుక్కుంటుంది

# ఒక చల్లని, ఒక మామూలు, ఒక వేడి రోజు ప్రయత్నించండి (temperatures మార్చి మళ్లీ run చేయండి)
temps = [55, 76, 92]   # INPUT: ప్రయత్నించాల్సిన temperatures (F)

for t in temps:
    chance = model.predict_proba([[t]])[0][1]      # class 1 (కొంటారు) కు probability
    answer = "buys" if model.predict([[t]])[0] == 1 else "does not buy"
    print(f"{t} F -> {answer} ({chance:.0%} chance of buying)")
