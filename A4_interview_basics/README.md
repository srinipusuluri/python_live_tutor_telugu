# అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10) (Appendix · Part 3 – Interview Q&A · Basics (10))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · ప్రాథమికం (10)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A4_B1_interpreted_or_compiled.py` | B1. Interpreted లేదా compiled? | - |
| `A4_B2_list_vs_tuple.py` | B2. List vs tuple | - |
| `A4_B3_mutable_vs_immutable.py` | B3. Mutable vs immutable | - |
| `A4_B4_vs_is.py` | B4. == vs is | - |
| `A4_B5_missing_dictionary_keys.py` | B5. Dictionary లో లేని keys | - |
| `A4_B6_break_continue_pass.py` | B6. break, continue, pass | - |
| `A4_B7_truthy_and_falsy_values.py` | B7. Truthy, falsy values | - |
| `A4_B8_are_strings_mutable.py` | B8. Strings mutable ఆ? | - |
| `A4_B9_what_does_range_return.py` | B9. range() ఏం ఇస్తుంది? | - |
| `A4_B10_try_except_else_finally.py` | B10. try / except / else / finally | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A4_interview_basics
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A4_B1_interpreted_or_compiled.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A4_interview_basics` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
