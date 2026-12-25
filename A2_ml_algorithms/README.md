# అనుబంధం · భాగం 2 – ML algorithms (11–20) (Appendix · Part 2 – ML algorithms (11–20))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 2 – ML algorithms (11–20)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A2_11_linear_regression.py` | 11. లీనియర్ రిగ్రెషన్ (Linear Regression) | - |
| `A2_12_logistic_regression.py` | 12. లాజిస్టిక్ రిగ్రెషన్ (Logistic Regression) | - |
| `A2_13_decision_tree.py` | 13. డెసిషన్ ట్రీ (Decision Tree) | - |
| `A2_14_random_forest.py` | 14. రాండమ్ ఫారెస్ట్ (Random Forest) | - |
| `A2_15_k_nearest_neighbors_knn.py` | 15. దగ్గరి పొరుగువారు (K-Nearest Neighbors) | - |
| `A2_16_support_vector_machine_svm.py` | 16. సపోర్ట్ వెక్టర్ మెషీన్ (SVM) | - |
| `A2_17_naive_bayes.py` | 17. నైవ్ బేయిస్ (Naive Bayes) | - |
| `A2_18_k_means_clustering.py` | 18. K-Means గుంపులు (K-Means Clustering) | - |
| `A2_19_rnn_text_classifier.py` | 19. RNN తో text వర్గీకరణ (RNN Text Classifier) | - |
| `A2_20_cnn_triangles_vs_squares.py` | 20. CNN: త్రిభుజాలు vs చతురస్రాలు | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

**కావలసిన packages:** ఈ folder లో ముందుగా `python -m pip install -r requirements.txt` run చేయండి. Google Colab లో వీటిలో చాలావరకు ముందే ఉంటాయి.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A2_ml_algorithms
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A2_11_linear_regression.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A2_ml_algorithms` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
