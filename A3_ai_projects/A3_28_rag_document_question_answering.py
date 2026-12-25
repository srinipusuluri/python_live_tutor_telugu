"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 148: 28. RAG డాక్యుమెంట్ ప్రశ్న-సమాధానం (RAG Document Question-Answering)

ఒక PDF ను upload చేసి, దాని text ను ముక్కలుగా విడగొట్టి, embeddings తయారుచేసి, ఎక్కువ సంబంధం ఉన్న chunks ను వెతికి తీసి (retrieve), వాటి నుంచే LLM సమాధానం ఇచ్చేలా చేస్తాం. దీన్నే Retrieval-Augmented Generation (RAG) అంటారు.

ఉదాహరణ: ఒక ప్రభుత్వ పథకం PDF లో "ఎవరు అర్హులు?" అని అడిగితే, ఆ విషయం ఉన్న పేజీలను మాత్రమే వెతికి, వాటి ఆధారంగా సమాధానం ఇస్తుంది.

Run చేయడానికి:  python A3_28_rag_document_question_answering.py

ఆశించిన output (Expected output):
    Example output:
    The document concludes that early testing reduces project cost.
    Sources: pages [4, 7]
"""

# pip install langchain langchain-community langchain-openai langchain-text-splitters faiss-cpu pypdf
# RAG: document లో సంబంధం ఉన్న భాగాలను వెతికి, వాటి నుంచే సమాధానం ఇస్తుంది
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

pages = PyPDFLoader("document.pdf").load()                              # 1. load (చదవడం)
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
chunks = splitter.split_documents(pages)                                # 2. split (ముక్కలు చేయడం)
store = FAISS.from_documents(chunks, OpenAIEmbeddings())                # 3. embed + store (embeddings చేసి దాచడం)
retriever = store.as_retriever(search_kwargs={"k": 3})                  # 4. ఎక్కువ సంబంధం ఉన్న 3 ముక్కలను retrieve చేస్తుంది

# సమాధానం రాసే model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# document నుంచి ఒక ప్రశ్నకు సమాధానం ఇస్తుంది
def ask(question):
    # ఎక్కువ సంబంధం ఉన్న ముక్కలను వెతుకుతుంది
    docs = retriever.invoke(question)
    # వాటిని ఒకే text block గా కలుపుతుంది
    context = "\n\n".join(doc.page_content for doc in docs)
    # ఆ text నుంచే సమాధానం ఇవ్వమని model ను అడుగుతుంది
    answer = llm.invoke(f"Use only this context to answer.\n\nContext:\n{context}\n\nQuestion: {question}")
    # ఏ pages వాడారో నమోదు చేస్తుంది (page numbers 0 నుంచి మొదలవుతాయి, అందుకే 1 కలుపుతాం)
    pages_used = sorted({doc.metadata.get("page", 0) + 1 for doc in docs})
    return answer.content, pages_used

# ఒక ప్రశ్న అడిగి, sources ను చూపిస్తుంది
answer, pages_used = ask("What is the main conclusion of the document?")
print(answer)
print("Sources: pages", pages_used)
