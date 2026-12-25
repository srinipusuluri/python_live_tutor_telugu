"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 147: 27. LangChain ప్రశ్న-సమాధానం యాప్ (LangChain Question-Answering App)

ఇచ్చిన context (సమాచారం) ను వాడి ప్రశ్నలకు సమాధానం ఇచ్చే chain ను తయారుచేస్తాం. prompt, model, output parser ఈ మూడింటినీ | operator తో కలుపుతాం.

సమాధానం context లో లేకపోతే model "I don't know" అని చెప్పాలి అని prompt లోనే చెబుతాం.

Run చేయడానికి:  python A3_27_langchain_question_answering_app.py

ఆశించిన output (Expected output):
    Example output:
    There are 60 quiz questions.
    I don't know
"""

# pip install langchain langchain-openai
# అవసరం: మీ environment లో OPENAI_API_KEY
# LangChain prompts, models, output tools ను కలుపుతుంది
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# context, question కోసం ఖాళీలు ఉన్న ఒక template
prompt = ChatPromptTemplate.from_template(
    "Answer the question using ONLY the context. If the answer is not there, say 'I don't know'.\n\n"
    "Context: {context}\n\nQuestion: {question}"
)
# temperature=0 సమాధానాలు ఒకేలా (consistent) ఉండేలా చూస్తుంది
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
chain = prompt | llm | StrOutputParser()          # prompt -> model -> plain text

# model వాడటానికి అనుమతి ఉన్న facts ఇవి మాత్రమే
context = "Python Zero-to-Practice has 110 guided lessons, a 60-question quiz and an environment setup guide."
print(chain.invoke({"context": context, "question": "How many quiz questions are there?"}))
# ఇది context లో లేదు, అందుకే I don't know అని వస్తుంది
print(chain.invoke({"context": context, "question": "Who created Java?"}))
