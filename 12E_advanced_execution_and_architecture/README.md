# 12E · అడ్వాన్స్‌డ్ execution & architecture (12E · Advanced execution & architecture)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **12E · అడ్వాన్స్‌డ్ execution & architecture** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `12E_01_exception_handling.py` | ఎర్రర్ల నిర్వహణ (Exception Handling) | - |
| `12E_02_file_handling.py` | ఫైల్ నిర్వహణ (File Handling) | - |
| `12E_03_modules_and_packages_custom.py` | సొంత మాడ్యూల్స్, ప్యాకేజీలు (Modules and Packages) | - |
| `12E_04_multithreading.py` | మల్టీథ్రెడింగ్ (Multithreading) | - |
| `12E_05_multiprocessing.py` | మల్టీప్రాసెసింగ్ (Multiprocessing) | - |
| `12E_06_asynchronous_programming.py` | అసింక్ ప్రోగ్రామింగ్ (Asynchronous Programming) | - |
| `12E_07_event_loops.py` | ఈవెంట్ లూప్స్ (Event Loops) | - |
| `12E_08_type_hinting.py` | టైప్ హింట్స్ (Type Hinting) | - |
| `12E_09_functional_programming.py` | ఫంక్షనల్ ప్రోగ్రామింగ్ (Functional Programming) | - |
| `12E_10_design_patterns.py` | డిజైన్ ప్యాటర్న్స్ (Design Patterns) | - |
| `12E_11_dependency_injection.py` | డిపెండెన్సీ ఇంజెక్షన్ (Dependency Injection) | - |
| `12E_12_memory_management.py` | మెమరీ నిర్వహణ (Memory Management) | - |
| `12E_13_profiling_and_optimization.py` | ప్రొఫైలింగ్, ఆప్టిమైజేషన్ (Profiling and Optimization) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/12E_advanced_execution_and_architecture
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 12E_01_exception_handling.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/12E_advanced_execution_and_architecture` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
