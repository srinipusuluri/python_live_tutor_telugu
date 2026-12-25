# అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) (Appendix · Part 3 – Interview Q&A · Real scenarios (10))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A7_R1_process_a_huge_log_file.py` | R1. చాలా పెద్ద log file ను process చేయడం | - |
| `A7_R2_remove_duplicates.py` | R2. Duplicates తీసేయడం | - |
| `A7_R3_most_common_words.py` | R3. ఎక్కువగా వచ్చే పదాలు (Most common words) | - |
| `A7_R4_safely_parse_an_api_response.py` | R4. API response ను సురక్షితంగా parse చేయడం | - |
| `A7_R5_retry_a_flaky_call.py` | R5. Flaky call ను మళ్ళీ ప్రయత్నించడం (Retry) | - |
| `A7_R6_clean_messy_data.py` | R6. గందరగోళ data ను శుభ్రం చేయడం (Clean messy data) | - |
| `A7_R7_validate_user_input.py` | R7. User input ను validate చేయడం | - |
| `A7_R8_build_a_rate_limiter.py` | R8. Rate limiter తయారు చేయడం | - |
| `A7_R9_logging_in_production.py` | R9. Production లో logging | - |
| `A7_R10_test_your_code.py` | R10. మీ code ను test చేయడం | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

**కావలసిన packages:** ఈ folder లో ముందుగా `python -m pip install -r requirements.txt` run చేయండి. Google Colab లో వీటిలో చాలావరకు ముందే ఉంటాయి.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A7_interview_real_scenarios
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A7_R1_process_a_huge_log_file.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A7_interview_real_scenarios` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
