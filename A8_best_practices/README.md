# అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) (Appendix · Part 4 – Python Best Practices (10))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A8_B1_naming_and_pep_8_style.py` | B1. పేర్లు, PEP 8 style | - |
| `A8_B2_type_hints_and_docstrings.py` | B2. Type hints, docstrings | - |
| `A8_B3_use_with_for_files_and_resources.py` | B3. Files, resources కోసం with వాడండి | - |
| `A8_B4_catch_specific_exceptions.py` | B4. నిర్దిష్ట exceptions ను catch చేయండి | - |
| `A8_B5_avoid_mutable_default_arguments.py` | B5. Mutable default arguments వద్దు | - |
| `A8_B6_write_pythonic_loops.py` | B6. Pythonic loops రాయడం | - |
| `A8_B7_use_dataclasses_for_data_containers.py` | B7. Data కోసం dataclasses వాడండి | - |
| `A8_B8_pathlib_and_f_strings.py` | B8. pathlib, f-strings | - |
| `A8_B9_choose_the_right_data_structure.py` | B9. సరైన data structure ఎంచుకోవడం | - |
| `A8_B10_config_secrets_and_the_main_guard.py` | B10. Config, secrets, main guard | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A8_best_practices
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A8_B1_naming_and_pep_8_style.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A8_best_practices` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
