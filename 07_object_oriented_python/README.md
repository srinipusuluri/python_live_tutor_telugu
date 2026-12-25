# 07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP) (07 · Object-oriented Python)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **07 · ఆబ్జెక్ట్-ఓరియెంటెడ్ Python (OOP)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `07_01_class.py` | క్లాస్ (Class) | - |
| `07_02_objects.py` | ఆబ్జెక్ట్స్ (Objects) | - |
| `07_03_constructor_init.py` | కన్‌స్ట్రక్టర్: __init__ | - |
| `07_04_inheritance.py` | వారసత్వం (Inheritance) | - |
| `07_05_polymorphism.py` | పాలిమార్ఫిజం (Polymorphism) | - |
| `07_06_encapsulation.py` | ఎన్‌క్యాప్సులేషన్ (Encapsulation) | - |
| `07_07_abstraction.py` | అబ్‌స్ట్రాక్షన్ (Abstraction) | - |
| `07_08_class_methods.py` | క్లాస్ మెథడ్స్ (Class methods) | - |
| `07_09_object_methods.py` | ఆబ్జెక్ట్ మెథడ్స్ (Object methods) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/07_object_oriented_python
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 07_01_class.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/07_object_oriented_python` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
