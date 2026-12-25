"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 129: 09. ఇంటి ధర అంచనా (House Price Predictor)

ఒక చిన్న sample dataset నుంచి linear regression ఉపయోగించి ఇళ్ల ధరలను అంచనా (predict) వేయండి.

Run చేయడానికి:  python A1_09_house_price_predictor.py

ఆశించిన output (Expected output):
    Predicted price: $315,463
    R-squared on training data: 0.9997
"""

# pandas data ను ఉంచుతుంది, scikit-learn నేర్చుకునే పని చేస్తుంది
import pandas as pd
from sklearn.linear_model import LinearRegression

# ఉదాహరణ ఇళ్లు: size, bedrooms, ఒక్కో ఇల్లు అమ్ముడైన ధర
data = pd.DataFrame({
    "sqft":     [800, 1000, 1200, 1500, 1800, 2200],
    "bedrooms": [2, 2, 3, 3, 4, 4],
    "price":    [165000, 198000, 250000, 296000, 370000, 435000],
})
# X కీ y కీ ఉన్న సంబంధాన్ని model నేర్చుకుంటుంది
X = data[["sqft", "bedrooms"]]       # ఇచ్చే విలువలు, inputs (features)
y = data["price"]                    # అంచనా వేయాల్సిన విలువ (target)

# fit() అనేది training step
model = LinearRegression().fit(X, y)

# model ఇంతకుముందు చూడని ఒక ఇంటి గురించి అడుగుతుంది
new_house = pd.DataFrame({"sqft": [1600], "bedrooms": [3]})
print(f"Predicted price: ${model.predict(new_house)[0]:,.0f}")
# score 1 కి దగ్గరగా ఉంటే line ఉదాహరణలకు బాగా సరిపోతుందని అర్థం
print("R-squared on training data:", round(model.score(X, y), 4))
