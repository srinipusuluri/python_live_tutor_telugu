# 12A · అడ్వాన్స్‌డ్ functions & expressions (12A · Advanced functions & expressions)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **12A · అడ్వాన్స్‌డ్ functions & expressions** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `12A_01_lambda_functions.py` | లాంబ్డా ఫంక్షన్లు (Lambda Functions) | - |
| `12A_02_map_function.py` | map() ఫంక్షన్ | - |
| `12A_03_filter_function.py` | filter() ఫంక్షన్ | - |
| `12A_04_reduce_function.py` | reduce() ఫంక్షన్ | - |
| `12A_05_list_comprehension.py` | లిస్ట్ కాంప్రహెన్షన్ (List Comprehension) | - |
| `12A_06_dictionary_comprehension.py` | డిక్షనరీ కాంప్రహెన్షన్ (Dictionary Comprehension) | - |
| `12A_07_set_comprehension.py` | సెట్ కాంప్రహెన్షన్ (Set Comprehension) | - |
| `12A_08_generator_expressions.py` | జనరేటర్ ఎక్స్‌ప్రెషన్స్ (Generator Expressions) | - |
| `12A_09_recursive_functions.py` | రికర్సివ్ ఫంక్షన్లు (Recursive Functions) | - |
| `12A_10_nested_functions.py` | లోపలి ఫంక్షన్లు (Nested Functions) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/12A_advanced_functions_and_expressions
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 12A_01_lambda_functions.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/12A_advanced_functions_and_expressions` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
