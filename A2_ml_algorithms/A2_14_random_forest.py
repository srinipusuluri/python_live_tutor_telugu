"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 134: 14. రాండమ్ ఫారెస్ట్ (Random Forest)

Random forest అనేది data లోని random భాగాల మీద చాలా decision trees ను train చేసి, ఆ trees అన్నీ vote వేసేలా చేస్తుంది. ఎక్కువ votes వచ్చిన సమాధానమే చివరి సమాధానం.

ఇక్కడ ఆ trees ఒక విద్యార్థి exam లో pass అవుతారో లేదో అంచనా (predict) వేస్తాయి.

Run చేయడానికి:  python A2_14_random_forest.py

ఆశించిన output (Expected output):
    Example output:
    Test accuracy: 0.89
    What mattered:
      study hours: 70%
      sleep hours: 13%
      attendance: 10%
      shoe size: 6%
    7h study, 8h sleep, 90% attendance -> pass (98% of the vote)
"""

# RANDOM FOREST: చాలా decision trees vote వేస్తాయి, ఇది సాధారణంగా ఒక్క tree కంటే ఎక్కువ కచ్చితంగా ఉంటుంది
# ఈరోజు ప్రశ్న: ఒక విద్యార్థి exam లో pass అవుతారా?
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# 300 practice విద్యార్థులను తయారుచేద్దాం (seed వల్ల ప్రతి run లో అవే విద్యార్థుల వివరాలు వస్తాయి)
rng = np.random.default_rng(42)
study = rng.uniform(0, 10, 300)        # రోజుకు చదివిన గంటలు
sleep = rng.uniform(4, 10, 300)        # రాత్రికి నిద్ర గంటలు
attendance = rng.uniform(50, 100, 300) # హాజరైన classes శాతం
shoe = rng.uniform(5, 12, 300)         # షూ సైజు (దీని ప్రభావం ఉండకూడదు!)

# చదువు, నిద్ర, హాజరు అన్నీ సహాయపడతాయి; అదృష్టం కొంచెం noise కలుపుతుంది
points = study * 6 + sleep * 4 + attendance * 0.4 + rng.normal(0, 5, 300)
passed = np.where(points > 87, "pass", "fail")

X = np.column_stack([study, sleep, attendance, shoe])
X_train, X_test, y_train, y_test = train_test_split(X, passed, test_size=0.25, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)  # 100 trees (చెట్లు)
model.fit(X_train, y_train)            # ప్రతి tree ఒక random sample నుంచి నేర్చుకుంటుంది
print("Test accuracy:", round(model.score(X_test, y_test), 2))

# trees కి ఏ విషయాలు ఎక్కువ ముఖ్యమయ్యాయి?
print("What mattered:")
names = ["study hours", "sleep hours", "attendance", "shoe size"]
for importance, name in sorted(zip(model.feature_importances_, names), reverse=True):
    print(f"  {name}: {importance:.0%}")

# ఒక కొత్త విద్యార్థి వివరాలు ఇచ్చి, మళ్ళీ run చేయండి
study_hours = 7       # INPUT: రోజుకు చదువు గంటలు
sleep_hours = 8       # INPUT: రాత్రికి నిద్ర గంటలు
attendance_pct = 90   # INPUT: హాజరు (శాతం)
shoe_size = 8         # INPUT: షూ సైజు

# ఈ విద్యార్థి గురించి forest ను అడుగుదాం
student = [study_hours, sleep_hours, attendance_pct, shoe_size]
chances = dict(zip(model.classes_, model.predict_proba([student])[0]))
answer = model.predict([student])[0]
print(f"{study_hours}h study, {sleep_hours}h sleep, {attendance_pct}% attendance -> {answer} ({chances[answer]:.0%} of the vote)")
