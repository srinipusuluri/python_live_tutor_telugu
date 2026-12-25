"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 186: R6. గందరగోళ data ను శుభ్రం చేయడం (Clean messy data)

❓ Interview ప్రశ్న: Duplicates, missing values ఉన్న ఒక గందరగోళ dataset మీకు వచ్చింది. దాన్ని ఎలా శుభ్రం చేస్తారు?

✅ సమాధానం: దాన్ని ఒక pandas DataFrame లోకి load చేసి, duplicate rows తీసేయండి. తర్వాత business rule ని బట్టి missing values ను నింపండి (సంఖ్యలకు median, text కు ఒక label) లేదా ఆ rows ను తీసేయండి (drop). ఫలితాన్ని isna().sum() తో చెక్ చేయండి, మీరు తీసుకున్న నిర్ణయాలను రాసి పెట్టండి (document చేయండి).

Run చేయడానికి:  python A7_R6_clean_messy_data.py

ఆశించిన output (Expected output):
      name   age     city
    0  Ana  25.0   Dallas
    1   Bo  28.0    Plano
    3   Cy  31.0  Unknown
    Missing values left: 0
"""

import pandas as pd

df = pd.DataFrame({
    "name": ["Ana", "Bo", "Bo", "Cy"],
    "age":  [25, None, None, 31],
    "city": ["Dallas", "Plano", "Plano", None],
})

df = df.drop_duplicates()
df["age"] = df["age"].fillna(df["age"].median())
df["city"] = df["city"].fillna("Unknown")

print(df)
print("Missing values left:", df.isna().sum().sum())
