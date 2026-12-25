"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 131: 11. లీనియర్ రిగ్రెషన్ (Linear Regression)

Linear regression data కి అన్నిటికంటే బాగా సరిపోయే ఒక సరళ రేఖ (straight line) గీసి, ఒక సంఖ్యను అంచనా వేస్తుంది. ఇక్కడ ఇంటి size నుంచి ఆ ఇంటి ధరను అంచనా వేస్తుంది.

Run చేయడానికి:  python A2_11_linear_regression.py

ఆశించిన output (Expected output):
    Example output:
    Price per extra square foot: $189
    Starting price: $17,771
    Predicted price for 1600 sq ft: $320,524
    R-squared: 0.963
"""

# LINEAR REGRESSION: ఇంకో సంఖ్య (ఇంటి size) నుంచి ఒక సంఖ్య (ఇంటి ధర) ను అంచనా వేస్తుంది
import numpy as np
from sklearn.linear_model import LinearRegression

# ఇప్పటికే అమ్ముడైన ఇళ్లు
size = np.array([[800], [1000], [1200], [1500], [1800], [2200]])  # square feet: ఒక్కో ఇంటికి ఒక row
price = np.array([170, 190, 265, 285, 385, 420])                  # అమ్మిన ధర, వేల dollars లో

model = LinearRegression()                         # బాగా సరిపోయే సరళ రేఖను గీస్తుంది
model.fit(size, price)                             # slope, మొదలయ్యే point ను నేర్చుకుంటుంది

# ప్రతి అదనపు square foot ఎంత ధర జోడిస్తుందో అదే slope (x 1000 వేలను dollars గా మారుస్తుంది)
print(f"Price per extra square foot: ${model.coef_[0] * 1000:,.0f}")
# line మొదలయ్యే చోటే intercept, అంటే 0 square feet దగ్గర
print(f"Starting price: ${model.intercept_ * 1000:,.0f}")

# ఈ విలువను మార్చి మళ్లీ run చేయండి
house_size = 1600   # INPUT: ఇంటి size (square feet)

# model చూడని ఇంటి ధరను అంచనా వేస్తుంది (predict కి rows ఉన్న list ఇవ్వాలి)
new_price = model.predict([[house_size]])[0]
print(f"Predicted price for {house_size} sq ft: ${new_price * 1000:,.0f}")

# ధరల pattern ను line ఎంతవరకు వివరిస్తుందో R-squared చెబుతుంది (1.0 అంటే పూర్తిగా సరిపోయింది)
print("R-squared:", round(model.score(size, price), 3))
