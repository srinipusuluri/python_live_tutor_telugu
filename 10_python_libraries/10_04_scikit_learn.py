"""Python Zero-to-Practice (తెలుగు) | 10 · Python లైబ్రరీలు | పాఠం 50: Scikit-learn లైబ్రరీ

Scikit-learn లో classical machine learning కోసం tools ఉంటాయి: data ను సిద్ధం చేయడం (preprocessing), model ను train చేయడం, దాన్ని పరీక్షించడం (evaluation), అంచనా వేయడం (prediction). ఈ ఉదాహరణ ఎక్కువగా వాడే పది tools చూపిస్తుంది.

Run చేయడానికి:  python 10_04_scikit_learn.py

ఆశించిన output (Expected output):
    Accuracy: 0.933
    [[10  0  0]
     [ 0  9  1]
     [ 0  1  9]]
    Cross-validation: 0.96
"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

X, y = load_iris(return_X_y=True)                       # 1. load_iris(): ఉదాహరణ (sample) data
X_train, X_test, y_train, y_test = train_test_split(    # 2. train_test_split(): data ను train, test గా విడదీస్తుంది
    X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()                               # 3. StandardScaler(): అన్నింటినీ ఒకే scale కు తెస్తుంది
scaler.fit_transform(X_train)                           # 4. fit_transform(): నేర్చుకుని, వెంటనే apply చేస్తుంది
model = make_pipeline(StandardScaler(),                 # 5. make_pipeline(): steps ను ఒక గొలుసులా కలుపుతుంది
                      LogisticRegression())
model.fit(X_train, y_train)                             # 6. fit(): model ను train చేస్తుంది
predictions = model.predict(X_test)                     # 7. predict(): labels ను అంచనా (predict) వేస్తుంది
print("Accuracy:", round(accuracy_score(y_test, predictions), 3))  # 8. accuracy_score()
print(confusion_matrix(y_test, predictions))            # 9. confusion_matrix(): model ఎక్కడ తప్పు చేసిందో చూపిస్తుంది
scores = cross_val_score(model, X, y, cv=5)             # 10. cross_val_score(): 5 రకాలుగా పరీక్షిస్తుంది
print("Cross-validation:", round(scores.mean(), 3))
