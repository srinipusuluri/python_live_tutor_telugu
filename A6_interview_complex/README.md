# అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) (Appendix · Part 3 – Interview Q&A · Complex (10))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A6_C1_the_gil.py` | C1. GIL (Global Interpreter Lock) | - |
| `A6_C2_method_resolution_order.py` | C2. Method Resolution Order (MRO) | - |
| `A6_C3_metaclasses.py` | C3. Metaclasses | - |
| `A6_C4_descriptors_and_property.py` | C4. Descriptors మరియు @property | - |
| `A6_C5_garbage_collection.py` | C5. Garbage collection (memory శుభ్రత) | - |
| `A6_C6_asyncio_threads_or_processes.py` | C6. asyncio, threads లేదా processes? | - |
| `A6_C7_late_binding_in_closures.py` | C7. Closures లో late binding | - |
| `A6_C8_memoization_with_lru_cache.py` | C8. lru_cache తో Memoization | - |
| `A6_C9_implement_an_lru_cache.py` | C9. LRU cache తయారు చేయడం | - |
| `A6_C10_eq_and_hash.py` | C10. __eq__ మరియు __hash__ | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A6_interview_complex
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A6_C1_the_gil.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A6_interview_complex` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
