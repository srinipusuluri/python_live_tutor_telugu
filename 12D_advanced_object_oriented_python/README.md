# 12D · అడ్వాన్స్‌డ్ OOP (12D · Advanced object-oriented Python)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **12D · అడ్వాన్స్‌డ్ OOP** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `12D_01_inheritance_advanced.py` | వారసత్వం లోతుగా (Inheritance, advanced) | - |
| `12D_02_multiple_inheritance.py` | బహుళ వారసత్వం (Multiple Inheritance) | - |
| `12D_03_polymorphism_advanced.py` | పాలిమార్ఫిజం లోతుగా (Polymorphism, advanced) | - |
| `12D_04_encapsulation_advanced.py` | ఎన్‌క్యాప్సులేషన్ లోతుగా (Encapsulation, advanced) | - |
| `12D_05_abstraction_abcs.py` | అబ్‌స్ట్రాక్షన్ (Abstraction, ABCs) | - |
| `12D_06_staticmethod.py` | @staticmethod డెకరేటర్ | - |
| `12D_07_classmethod.py` | @classmethod డెకరేటర్ | - |
| `12D_08_property.py` | @property డెకరేటర్ | - |
| `12D_09_magic_methods.py` | మ్యాజిక్ మెథడ్స్ (Magic Methods) | - |
| `12D_10_dataclasses.py` | డేటాక్లాసెస్ (Dataclasses) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/12D_advanced_object_oriented_python
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 12D_01_inheritance_advanced.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/12D_advanced_object_oriented_python` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
