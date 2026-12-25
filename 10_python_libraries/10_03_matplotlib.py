"""Python Zero-to-Practice (తెలుగు) | 10 · Python లైబ్రరీలు | పాఠం 49: Matplotlib లైబ్రరీ

Matplotlib charts, visualizations (బొమ్మల రూపంలో data) తయారుచేస్తుంది. దీనిలో ఎక్కువగా వాడే plotting interface పేరు pyplot. ఈ ఉదాహరణ ఎక్కువగా వాడే పది functions చూపిస్తుంది, charts output కింద కనిపిస్తాయి.

Run చేయడానికి:  python 10_03_matplotlib.py

ఆశించిన output (Expected output):
    Drew 4 charts
"""

import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [10, 15, 12, 18]

plt.figure(figsize=(9, 6))                   # 1. figure(): కొత్త chart canvas
plt.subplot(2, 2, 1)                         # 2. subplot(): ఒకే చోట చాలా charts
plt.plot(months, sales, label="Sales")       # 3. plot(): line chart గీస్తుంది
plt.title("Line")                            # 4. title(): chart కు శీర్షిక (heading)
plt.legend()                                 # 5. legend(): ఏ line దేనిదో వివరిస్తుంది
plt.subplot(2, 2, 2)
plt.bar(months, sales)                       # 6. bar(): bar chart గీస్తుంది
plt.xlabel("Month")                          # 7. xlabel(): x-axis కు పేరు పెడుతుంది
plt.ylabel("Units")                          # 8. ylabel(): y-axis కు పేరు పెడుతుంది
plt.subplot(2, 2, 3)
plt.scatter([1, 2, 3, 4], sales)             # 9. scatter(): చుక్కలు (dots)
plt.subplot(2, 2, 4)
plt.hist([5, 7, 7, 8, 8, 8, 9, 10], bins=5)  # 10. hist(): విలువలు ఎలా పరుచుకున్నాయో (distribution)
plt.tight_layout()
plt.show()
print("Drew 4 charts")
