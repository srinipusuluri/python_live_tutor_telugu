"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 123: 03. వ్యక్తిగత ఖర్చుల ట్రాకర్ (Personal Expense Tracker)

మీ ఖర్చులను నమోదు చేయండి, మొత్తాలు (totals) లెక్కించండి. ఒక table, ఒక chart సహాయంతో మీ డబ్బు ఎక్కడికి వెళ్తోందో చూడండి.

Run చేయడానికి:  python A1_03_personal_expense_tracker.py

ఆశించిన output (Expected output):
    Total spent: 104.5
    category
    Food         43.25
    Fun          40.00
    Transport    21.25
    Name: amount, dtype: float64
    Chart saved: expenses.png
"""

# pandas tables తో పనిచేస్తుంది, matplotlib charts గీస్తుంది
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # file లోకి గీస్తుంది, window అవసరం లేదు
import matplotlib.pyplot as plt

# ప్రతి dictionary ఒక కొనుగోలు
expenses = [
    {"date": "2026-12-01", "category": "Food",      "amount": 24.50},
    {"date": "2026-12-02", "category": "Transport", "amount": 12.00},
    {"date": "2026-12-03", "category": "Food",      "amount": 18.75},
    {"date": "2026-12-04", "category": "Fun",       "amount": 40.00},
    {"date": "2026-12-05", "category": "Transport", "amount": 9.25},
]
# list ను ఒక table (DataFrame) గా మారుస్తుంది
df = pd.DataFrame(expenses)
# date text ను నిజమైన dates గా మారుస్తుంది
df["date"] = pd.to_datetime(df["date"])

# amount column లోని విలువలన్నీ కూడుతుంది
print("Total spent:", round(df["amount"].sum(), 2))
# rows ను category వారీగా group చేసి, ప్రతి group మొత్తం లెక్కిస్తుంది, పెద్దది ముందు
by_category = df.groupby("category")["amount"].sum().sort_values(ascending=False)
print(by_category)

by_category.plot(kind="bar", title="Spending by category")   # chart గీస్తుంది
# chart కు label పెట్టి, layout సరిచేసి, save చేస్తుంది
plt.ylabel("Dollars")
plt.tight_layout()
plt.savefig("expenses.png")
print("Chart saved: expenses.png")
