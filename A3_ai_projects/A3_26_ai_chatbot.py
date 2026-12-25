"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 146: 26. AI చాట్‌బాట్ (AI Chatbot)

LLM API తో మాట్లాడే chatbot ను తయారుచేస్తాం. ప్రతిసారి conversation history (ఇప్పటివరకు జరిగిన సంభాషణ) మొత్తం పంపిస్తాం, అందుకే bot ముందు messages ను గుర్తుంచుకుంటుంది.

ఉదాహరణ: లక్ష్మి "నా పేరు లక్ష్మి" అని చెప్పి, తర్వాత "నా పేరు ఏమిటి?" అని అడిగితే, history పంపడం వల్లే bot సరైన సమాధానం ఇస్తుంది.

Run చేయడానికి:  python A3_26_ai_chatbot.py

ఆశించిన output (Expected output):
    ఉదాహరణ session (Example session):
    You: What is a list?
    Bot: A list is an ordered, changeable collection of items written in square brackets.
"""

# pip install openai
# అవసరం: OPENAI_API_KEY environment variable లో ఒక API key
# OpenAI models తో మాట్లాడటానికి library
from openai import OpenAI

MODEL = "gpt-4o-mini"                 # మీ account కు అందుబాటులో ఉన్న ఏ chat model అయినా వాడవచ్చు
client = OpenAI()                     # OPENAI_API_KEY ను తనంతట తానే చదువుతుంది

# system message bot ఎలా ప్రవర్తించాలో చెబుతుంది
history = [{"role": "system", "content": "You are a friendly Python tutor. Keep answers short."}]
print("Type 'quit' to stop.")

# user quit అని type చేసే వరకు chat కొనసాగుతుంది
while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"quit", "exit"}:
        break
    # మీ message ను conversation లో కలుపుతుంది
    history.append({"role": "user", "content": user_text})
    # bot కు context ఉండేలా మొత్తం conversation ను పంపిస్తుంది
    response = client.chat.completions.create(model=MODEL, messages=history)
    # response నుంచి reply text ను బయటకు తీస్తుంది
    answer = response.choices[0].message.content
    history.append({"role": "assistant", "content": answer})    # reply ను గుర్తుంచుకుంటుంది
    print("Bot:", answer)
