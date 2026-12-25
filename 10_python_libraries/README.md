# 10 · Python లైబ్రరీలు (Python libraries)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **10 · Python లైబ్రరీలు** భాగానికి run చేయగల source code ఇది.
Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `10_01_numpy.py` | NumPy లైబ్రరీ | packages |
| `10_02_pandas.py` | Pandas లైబ్రరీ | packages |
| `10_03_matplotlib.py` | Matplotlib లైబ్రరీ | packages |
| `10_04_scikit_learn.py` | Scikit-learn లైబ్రరీ | packages |
| `10_05_tensorflow.py` | TensorFlow ఫ్రేమ్‌వర్క్ | packages |
| `10_06_pytorch.py` | PyTorch ఫ్రేమ్‌వర్క్ | packages |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

**కావలసిన packages:** `matplotlib`, `numpy`, `pandas`, `scikit-learn`, `tensorflow`, `torch` (`requirements.txt` లో ఉన్నాయి). ముందుగా ఈ folder లో `python -m pip install -r requirements.txt` run చేయండి. Google Colab లో ఇవన్నీ ముందే ఉంటాయి. TensorFlow, PyTorch పాఠాలు browser లో run కావు; వాటిని Colab లో లేదా మీ computer లో run చేయండి.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/10_python_libraries
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 10_01_numpy.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/10_python_libraries` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
