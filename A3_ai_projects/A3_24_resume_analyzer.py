"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 144: 24. Resume విశ్లేషణ (Resume Analyzer)

ఒక resume PDF నుంచి skills, చదువు (education), అనుభవం (experience) వివరాలను తీసి, క్రమబద్ధమైన (structured) సమాచారంగా మారుస్తుంది.

Run చేయడానికి:  python A3_24_resume_analyzer.py

ఆశించిన output (Expected output):
    Example output:
    {
      "email": "ana@example.com",
      "years_experience": 5,
      "skills": ["python", "sql"],
      "education": ["B.Tech, Example University"],
      "organizations": ["Example Corp"]
    }
"""

# pip install pypdf spacy
# python -m spacy download en_core_web_sm
# re text patterns ను కనుగొంటుంది, spaCy భాషను అర్థం చేసుకుంటుంది
import json
import re
import spacy
from pypdf import PdfReader

# మనం వెతుకుతున్న skills
SKILLS = {"python", "sql", "salesforce", "aws", "docker", "pandas", "machine learning"}
# చిన్న English language model ను load చేద్దాం
nlp = spacy.load("en_core_web_sm")

# resume నుంచి మొత్తం text చదువుదాం
reader = PdfReader("resume.pdf")
text = "\n".join(page.extract_text() or "" for page in reader.pages)
document = nlp(text)

# Regular expressions email, అనుభవ సంవత్సరాలు (years of experience), education ను కనుగొంటాయి
email = re.search(r"[\w.]+@[\w.]+\.\w+", text)
years = re.search(r"(\d+)\+?\s*years", text, re.IGNORECASE)
education = [line.strip() for line in text.splitlines()
             if re.search(r"university|college|bachelor|master|b\.?tech|m\.?tech", line, re.IGNORECASE)]

# మనం కనుగొన్నవన్నీ ఒకే dictionary లో పెడదాం
result = {
    "email": email.group() if email else None,
    "years_experience": int(years.group(1)) if years else None,
    "skills": sorted(skill for skill in SKILLS if skill in text.lower()),
    "education": education[:3],
    "organizations": sorted({e.text for e in document.ents if e.label_ == "ORG"})[:5],
}
# సులభంగా చదవగలిగే layout లో print చేద్దాం
print(json.dumps(result, indent=2))
