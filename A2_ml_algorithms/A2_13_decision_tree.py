"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 133: 13. డెసిషన్ ట్రీ (Decision Tree)

Decision tree ఒక సమాధానం వచ్చేవరకు వరుసగా అవును/కాదు ప్రశ్నలు అడుగుతుంది. ఇక్కడ homework, temperature, వర్షం ఆధారంగా మీరు బయట ఎప్పుడు ఆడుకోవచ్చో అది నేర్చుకుంటుంది.

Run చేయడానికి:  python A2_13_decision_tree.py

ఆశించిన output (Expected output):
    Example output:
    |--- homework_done <= 0.50
    |   |--- class: no
    |--- homework_done >  0.50
    |   |--- temperature <= 95.50
    |   |   |--- raining <= 0.50
    |   |   |   |--- class: yes
    |   |   |--- raining >  0.50
    |   |   |   |--- class: no
    |   |--- temperature >  95.50
    |   |   |--- class: no
    
    raining=0, homework_done=1, temp=78 -> play: yes
"""

# DECISION TREE: మీరు చదవగలిగే అవును/కాదు ప్రశ్నల గొలుసు
# ఈరోజు ప్రశ్న: నేను బయట ఆడుకోవచ్చా?
from sklearn.tree import DecisionTreeClassifier, export_text

# ప్రతి row ఒక పాత రోజు: [raining (1=అవును), homework done (1=అవును), temperature (F లో)]
days = [
    [0, 1, 72], [0, 1, 85], [0, 1, 65], [0, 1, 90],     # వర్షం లేదు, homework అయిపోయింది, హాయిగా ఉంది
    [1, 1, 70], [1, 1, 80], [1, 0, 75],                 # వర్షం పడిన రోజులు
    [0, 0, 68], [0, 0, 82], [0, 0, 74],                 # homework పూర్తి కాలేదు
    [0, 1, 101], [0, 1, 105],                           # మరీ వేడిగా ఉంది
]
# ఆ ప్రతి రోజు ఏమి జరిగిందో, అదే క్రమంలో
played = ["yes", "yes", "yes", "yes",
          "no", "no", "no",
          "no", "no", "no",
          "no", "no"]

model = DecisionTreeClassifier(random_state=42)     # tree తన ప్రశ్నలను తానే ఎంచుకుంటుంది
model.fit(days, played)                             # పాత రోజుల నుంచి నేర్చుకుంటుంది

# tree నేర్చుకున్న ప్రశ్నలను చూపిస్తుంది
print(export_text(model, feature_names=["raining", "homework_done", "temperature"]))

# ఈరోజు ఎలా ఉందో చెప్పి, మళ్లీ run చేయండి
raining = 0         # INPUT: వర్షం పడుతోందా? (1 = అవును, 0 = కాదు)
homework_done = 1   # INPUT: Homework అయిపోయిందా? (1 = అవును, 0 = కాదు)
temperature = 78    # INPUT: ఉష్ణోగ్రత (F)

answer = model.predict([[raining, homework_done, temperature]])[0]
print(f"raining={raining}, homework_done={homework_done}, temp={temperature} -> play: {answer}")
