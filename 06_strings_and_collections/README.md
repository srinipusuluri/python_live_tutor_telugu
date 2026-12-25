# 06 · స్ట్రింగ్స్ & కలెక్షన్లు (06 · Strings & collections)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **06 · స్ట్రింగ్స్ & కలెక్షన్లు** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `06_01_strings.py` | స్ట్రింగ్స్ (Strings) | - |
| `06_02_string_operators.py` | స్ట్రింగ్ ఆపరేటర్లు (String operators) | - |
| `06_03_string_slicing.py` | స్ట్రింగ్ స్లైసింగ్ (String slicing) | - |
| `06_04_string_methods.py` | స్ట్రింగ్ మెథడ్స్ (String methods) | - |
| `06_05_list_comprehension.py` | లిస్ట్ కాంప్రహెన్షన్ (List comprehension) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/06_strings_and_collections
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 06_01_strings.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/06_strings_and_collections` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
