"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 126: 06. PDF నుంచి text తీయడం (PDF Text Extractor)

PDF documents నుంచి text ను page వారీగా తీసి, దాన్ని ఒక TXT file లో save చేయండి.

Run చేయడానికి:  python A1_06_pdf_text_extractor.py

ఆశించిన output (Expected output):
    Example output:
    Extracted 3 pages to output.txt
"""

# pip install pypdf
# pypdf PDF files ను తెరిచి చదువుతుంది
from pypdf import PdfReader

# PDF లోని text అంతా ఒక text file లోకి copy చేస్తుంది
def extract_text(pdf_path, txt_path="output.txt"):
    reader = PdfReader(pdf_path)
    # ప్రతి page text ను ఇక్కడ సేకరిస్తుంది
    pages = []
    # enumerate pages ను 1 నుంచి లెక్కిస్తుంది
    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""            # page లో text లేకపోతే empty string
        pages.append(f"--- Page {number} ---\n{text}")
    # అన్నింటినీ file లోకి ఒక page తర్వాత ఒక page రాస్తుంది
    with open(txt_path, "w", encoding="utf-8") as file:
        file.write("\n".join(pages))
    # ఎన్ని pages చదివిందో చెబుతుంది
    return len(reader.pages)

count = extract_text("sample.pdf")                  # sample.pdf అనే PDF ను ఈ script పక్కనే (అదే folder లో) ఉంచండి
print(f"Extracted {count} pages to output.txt")
