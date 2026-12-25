"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 136: 16. సపోర్ట్ వెక్టర్ మెషీన్ (SVM)

SVM, classes ను వేరుచేసే హద్దు (boundary) ను, వాటి మధ్య వీలైనంత వెడల్పైన ఖాళీ (gap) ఉండేలా కనుగొంటుంది. Kernels వల్ల ఆ boundary వంపు (curve) తో కూడా ఉండగలదు.

Run చేయడానికి:  python A2_16_support_vector_machine_svm.py

ఆశించిన output (Expected output):
    Test accuracy: 0.982
    First 5 predictions: ['malignant', 'benign', 'malignant', 'benign', 'malignant']
"""

# SUPPORT VECTOR MACHINE: classes మధ్య అత్యంత వెడల్పైన gap ఉండేలా boundary గీస్తుంది
# data, splitting, scaling, SVM కోసం tools
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

# testing కోసం 20% పక్కన పెడదాం
data = load_breast_cancer()                         # tumor కొలతలు: 2 classes
X_train, X_test, y_train, y_test = train_test_split(
    # target 0 = malignant (ప్రమాదకరమైనది), 1 = benign (ప్రమాదం లేనిది)
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target)

# వీటిని మార్చి మళ్ళీ run చేయండి
C_value = 1.0   # INPUT: C (ఎక్కువ అయితే = training లో తక్కువ తప్పులకే అనుమతి)
show_count = 5  # INPUT: ఎన్ని predictions చూపించాలి

# SVM మీద scale ప్రభావం ఎక్కువ, అందుకే ముందుగా columns ను standardize చేయాలి
# ముందు scale, తర్వాత classify, రెండూ ఒకే pipeline గా
model = make_pipeline(StandardScaler(), SVC(kernel="rbf", C=C_value))
# scaler కేవలం training rows నుంచే నేర్చుకుంటుంది, దీనివల్ల leakage జరగదు
model.fit(X_train, y_train)
# accuracy కొలిచి, కొన్ని predictions చూపిద్దాం
print("Test accuracy:", round(model.score(X_test, y_test), 3))
# 0, 1 సమాధానాలను మళ్ళీ చదవగలిగే పేర్లుగా మారుస్తుంది
print(f"First {show_count} predictions:", [str(data.target_names[p]) for p in model.predict(X_test[:show_count])])
