"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 172: C2. Method Resolution Order (MRO)

❓ Interview ప్రశ్న: MRO అంటే ఏమిటి, multiple inheritance లో super() ఎలా పనిచేస్తుంది?

✅ సమాధానం: Method Resolution Order అంటే ఒక method కోసం Python classes ను వెతికే వరుస. ఇది C3 linearization ను వాడుతుంది; దీనిలో ప్రతి class తన parents కంటే ముందు వస్తుంది, class statement లో రాసిన వరుసను కూడా పాటిస్తుంది. super() అంటే 'parent' అని కాదు; 'MRO లో తర్వాతి class' అని అర్థం. diamond ఆకారంలో cooperative multiple inheritance పనిచేయడానికి కారణం ఇదే.

Run చేయడానికి:  python A6_C2_method_resolution_order.py

ఆశించిన output (Expected output):
    D > B > C > A
    ['D', 'B', 'C', 'A', 'object']
"""

class A:
    def hello(self):
        return "A"

class B(A):
    def hello(self):
        return "B > " + super().hello()

class C(A):
    def hello(self):
        return "C > " + super().hello()

class D(B, C):                               # diamond (వజ్రం) ఆకారం
    def hello(self):
        return "D > " + super().hello()

print(D().hello())
print([cls.__name__ for cls in D.__mro__])
