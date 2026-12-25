# అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) (Appendix · Part 3 – Interview Q&A · Intermediate (10))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A5_I1_list_comprehension_vs_generator.py` | I1. List comprehension vs generator తేడా | - |
| `A5_I2_what_is_a_decorator.py` | I2. Decorator అంటే ఏమిటి? | - |
| `A5_I3_shallow_vs_deep_copy.py` | I3. Shallow copy vs deep copy | - |
| `A5_I4_iterable_iterator_generator.py` | I4. Iterable, iterator, generator తేడా | - |
| `A5_I5_mutable_default_argument.py` | I5. Mutable default argument సమస్య | - |
| `A5_I6_args_and_kwargs.py` | I6. *args మరియు **kwargs | - |
| `A5_I7_context_managers.py` | I7. Context managers (with) | - |
| `A5_I8_instance_class_and_static_methods.py` | I8. Instance, class, static methods | - |
| `A5_I9_scope_and_legb.py` | I9. Scope మరియు LEGB నియమం | - |
| `A5_I10_sorted_and_key_functions.py` | I10. sorted() మరియు key functions | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A5_interview_intermediate
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A5_I1_list_comprehension_vs_generator.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A5_interview_intermediate` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
