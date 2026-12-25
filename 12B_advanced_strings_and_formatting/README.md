# 12B · అడ్వాన్స్‌డ్ strings & formatting (12B · Advanced strings & formatting)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **12B · అడ్వాన్స్‌డ్ strings & formatting** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `12B_01_f_strings.py` | f-స్ట్రింగ్స్ (F-Strings) | - |
| `12B_02_string_formatting.py` | స్ట్రింగ్ ఫార్మాటింగ్ (String Formatting) | - |
| `12B_03_raw_strings.py` | రా స్ట్రింగ్స్ (Raw Strings) | - |
| `12B_04_multiline_strings.py` | అనేక లైన్ల స్ట్రింగ్స్ (Multiline Strings) | - |
| `12B_05_reverse_and_step_slicing.py` | రివర్స్ & స్టెప్ స్లైసింగ్ (Reverse & Step Slicing) | - |
| `12B_06_regular_expressions.py` | రెగ్యులర్ ఎక్స్‌ప్రెషన్స్ (Regular Expressions) | - |
| `12B_07_string_interpolation.py` | స్ట్రింగ్ ఇంటర్‌పొలేషన్ (String Interpolation) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/12B_advanced_strings_and_formatting
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 12B_01_f_strings.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/12B_advanced_strings_and_formatting` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
