# అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) (Appendix · Part 2 – AI projects (21–30))

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30)** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `A3_21_ai_sentiment_analyzer.py` | 21. AI భావ విశ్లేషణ (Sentiment Analyzer) | - |
| `A3_22_image_classification.py` | 22. బొమ్మల వర్గీకరణ (Image Classification) | - |
| `A3_23_handwritten_digit_recognition.py` | 23. చేతిరాత అంకెల గుర్తింపు (Digit Recognition) | - |
| `A3_24_resume_analyzer.py` | 24. Resume విశ్లేషణ (Resume Analyzer) | - |
| `A3_25_ai_document_summarizer.py` | 25. AI డాక్యుమెంట్ సారాంశం (AI Document Summarizer) | - |
| `A3_26_ai_chatbot.py` | 26. AI చాట్‌బాట్ (AI Chatbot) | input |
| `A3_27_langchain_question_answering_app.py` | 27. LangChain ప్రశ్న-సమాధానం యాప్ (LangChain Question-Answering App) | - |
| `A3_28_rag_document_question_answering.py` | 28. RAG డాక్యుమెంట్ ప్రశ్న-సమాధానం (RAG Document Question-Answering) | - |
| `A3_29_pdf_ai_chatbot.py` | 29. PDF AI చాట్‌బాట్ (PDF AI Chatbot) | input |
| `A3_30_simple_ai_agent.py` | 30. సింపుల్ AI ఏజెంట్ (Simple AI Agent) | - |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

**కావలసిన packages:** ఈ folder లో ముందుగా `python -m pip install -r requirements.txt` run చేయండి. Google Colab లో వీటిలో చాలావరకు ముందే ఉంటాయి.

**API key:** AI Chatbot నుంచి Simple AI Agent వరకు (26-30) ఉన్న పాఠాలకు మీ సొంత `OPENAI_API_KEY` కావాలి. దాన్ని కోడ్ లో రాయకండి, GitHub లో పెట్టకండి; environment variable గా set చేయండి (`export OPENAI_API_KEY=...` macOS/Linux, `setx OPENAI_API_KEY ...` Windows, లేదా Colab లో `getpass`). PDF AI Chatbot ను `streamlit run` తో run చేయండి.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/A3_ai_projects
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python A3_21_ai_sentiment_analyzer.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/A3_ai_projects` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
