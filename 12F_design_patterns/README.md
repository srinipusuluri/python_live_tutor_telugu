# 12F · డిజైన్ ప్యాటర్న్స్ (12F · Design patterns)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **12F · డిజైన్ ప్యాటర్న్స్** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `12F_01_singleton.py` | Singleton ప్యాటర్న్ | - |
| `12F_02_factory.py` | Factory ప్యాటర్న్ | - |
| `12F_03_builder.py` | Builder ప్యాటర్న్ | - |
| `12F_04_adapter.py` | Adapter ప్యాటర్న్ | - |
| `12F_05_decorator.py` | Decorator ప్యాటర్న్ | - |
| `12F_06_facade.py` | Facade ప్యాటర్న్ | - |
| `12F_07_observer.py` | Observer ప్యాటర్న్ | - |
| `12F_08_strategy.py` | Strategy ప్యాటర్న్ | - |
| `12F_09_command.py` | Command ప్యాటర్న్ | - |
| `12F_10_iterator.py` | Iterator ప్యాటర్న్ | - |
| `12F_11_template_method.py` | Template Method ప్యాటర్న్ | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/12F_design_patterns
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 12F_01_singleton.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/12F_design_patterns` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
