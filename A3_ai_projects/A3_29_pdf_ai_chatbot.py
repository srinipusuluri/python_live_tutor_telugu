"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 149: 29. PDF AI చాట్‌బాట్ (PDF AI Chatbot)

Streamlit తో తయారుచేసిన web interface లో మీ సొంత PDF files తో chat చేయవచ్చు. ప్రతి సమాధానం కింద source references (ఏ పేజీ నుంచి వచ్చిందో) చూపిస్తుంది.

Run చేయడానికి:  python A3_29_pdf_ai_chatbot.py

ఆశించిన output (Expected output):
    A browser tab opens at http://localhost:8501 with an upload box, a chat input and a source caption under each answer.
"""

# pip install streamlit langchain langchain-community langchain-openai langchain-text-splitters faiss-cpu pypdf
# app.py గా save చేసి run చేయండి: streamlit run app.py
# Streamlit ఒక Python script ను web app గా మారుస్తుంది
import streamlit as st
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

# page title, upload button
st.title("📄 Chat with your PDF")
uploaded = st.file_uploader("Upload a PDF", type="pdf")

# search index ను ఒక్కసారే తయారుచేసి, clicks మధ్య గుర్తుంచుకుంటుంది
if uploaded and "store" not in st.session_state:
    reader = PdfReader(uploaded)
    texts, metas = [], []
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    # ప్రతి page ను ముక్కలుగా కోసి, page number ను నమోదు చేస్తుంది
    for number, page in enumerate(reader.pages, start=1):
        for piece in splitter.split_text(page.extract_text() or ""):
            texts.append(piece)
            metas.append({"page": number})
    # అర్థం (meaning) ఆధారంగా వెతకడానికి వీలుగా ముక్కలను దాచుకుంటుంది
    st.session_state.store = FAISS.from_texts(texts, OpenAIEmbeddings(), metadatas=metas)

# page కింద భాగంలో ఉండే chat box
question = st.chat_input("Ask something about the PDF")
# సరిపోయే ముక్కలను వెతికి, సమాధానం ఇవ్వమని model ను అడుగుతుంది
if question and "store" in st.session_state:
    docs = st.session_state.store.similarity_search(question, k=3)
    context = "\n\n".join(d.page_content for d in docs)
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    answer = llm.invoke(f"Answer using only this context:\n{context}\n\nQuestion: {question}").content
    # ప్రశ్న, సమాధానం, page numbers ను చూపిస్తుంది
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        st.write(answer)
        st.caption("Sources: pages " + ", ".join(str(p) for p in sorted({d.metadata['page'] for d in docs})))
