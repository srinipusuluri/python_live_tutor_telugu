# 12C · అడ్వాన్స్‌డ్ programming concepts (12C · Advanced programming concepts)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **12C · అడ్వాన్స్‌డ్ programming concepts** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `12C_01_decorators.py` | డెకరేటర్లు (Decorators) | - |
| `12C_02_generators.py` | జనరేటర్లు (Generators) | - |
| `12C_03_iterators.py` | ఇటరేటర్లు (Iterators) | - |
| `12C_04_closures.py` | క్లోజర్లు (Closures) | - |
| `12C_05_args.py` | *args తో ఎన్నైనా arguments | - |
| `12C_06_kwargs.py` | **kwargs తో పేరున్న arguments | - |
| `12C_07_unpacking.py` | అన్‌ప్యాకింగ్ (Unpacking) | - |
| `12C_08_context_managers.py` | కాంటెక్స్ట్ మేనేజర్లు (Context Managers) | - |
| `12C_09_enumerate.py` | enumerate() ఫంక్షన్ | - |
| `12C_10_zip.py` | zip() ఫంక్షన్ | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/12C_advanced_programming_concepts
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 12C_01_decorators.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/12C_advanced_programming_concepts` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
