# అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) (Appendix · Part 1 – Python projects (1–10))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A1_01_qr_code_generator.py` | 01. QR కోడ్ తయారీ (QR Code Generator) | - |
| `A1_02_password_generator.py` | 02. Password తయారీ (Password Generator) | - |
| `A1_03_personal_expense_tracker.py` | 03. వ్యక్తిగత ఖర్చుల ట్రాకర్ (Personal Expense Tracker) | - |
| `A1_04_text_to_speech_converter.py` | 04. Text ను మాటగా మార్చడం (Text-to-Speech Converter) | - |
| `A1_05_weather_information_app.py` | 05. వాతావరణ సమాచారం App (Weather Information App) | - |
| `A1_06_pdf_text_extractor.py` | 06. PDF నుంచి text తీయడం (PDF Text Extractor) | - |
| `A1_07_image_processing_tool.py` | 07. Image ప్రాసెసింగ్ టూల్ (Image Processing Tool) | - |
| `A1_08_website_data_extractor.py` | 08. Website డేటా సేకరణ (Website Data Extractor) | - |
| `A1_09_house_price_predictor.py` | 09. ఇంటి ధర అంచనా (House Price Predictor) | - |
| `A1_10_email_spam_classifier.py` | 10. Email Spam గుర్తింపు (Email Spam Classifier) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

**కావలసిన packages:** ఈ folder లో ముందుగా `python -m pip install -r requirements.txt` run చేయండి. Google Colab లో వీటిలో చాలావరకు ముందే ఉంటాయి.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A1_python_projects
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A1_01_qr_code_generator.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A1_python_projects` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
