"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 150: 30. సింపుల్ AI ఏజెంట్ (Simple AI Agent)

ఏ tool ను వాడాలో (calculator లేదా date utility) తానే నిర్ణయించుకుని, దాన్ని run చేసి, వచ్చిన result తో సమాధానం ఇచ్చే agent ను తయారుచేస్తాం. చాలా AI agents వెనుక ఉండే ముఖ్యమైన loop ఇదే.

Calculator లో కేవలం గణిత అక్షరాలను మాత్రమే అనుమతిస్తాం, ఎందుకంటే eval ఏ code నైనా run చేయగలదు.

Run చేయడానికి:  python A3_30_simple_ai_agent.py

ఆశించిన output (Expected output):
    Example output:
    15% of 240 is 36, and today's date is 2026-12-09.
"""

# pip install openai
# అవసరం: మీ environment లో OPENAI_API_KEY
# agent అంటే మీరు ఇచ్చిన tools ను వాడగలిగే model
import datetime
import json
from openai import OpenAI

client = OpenAI()
MODEL = "gpt-4o-mini"

# Tool 1: లెక్కలు (arithmetic) చేస్తుంది
def calculator(expression):
    allowed = set("0123456789+-*/(). ")
    # గణిత అక్షరాలను మాత్రమే అనుమతిస్తుంది, ఎందుకంటే eval code ను run చేయగలదు
    if not set(expression) <= allowed:
        return "Error: only numbers and + - * / ( ) are allowed"
    return str(eval(expression, {"__builtins__": {}}, {}))

# Tool 2: ఈ రోజు తేదీ చెబుతుంది
def today():
    return datetime.date.today().isoformat()

# ప్రతి tool పేరును దాని Python function తో జత చేస్తుంది
TOOLS = {"calculator": calculator, "today": today}
# model కు ఎప్పుడు వాడాలో తెలిసేలా tools ను వివరిస్తుంది
tool_specs = [
    {"type": "function", "function": {
        "name": "calculator", "description": "Evaluate a basic arithmetic expression",
        "parameters": {"type": "object", "properties": {"expression": {"type": "string"}}, "required": ["expression"]}}},
    {"type": "function", "function": {
        "name": "today", "description": "Get today's date",
        "parameters": {"type": "object", "properties": {}}}},
]

# agent loop: ఆలోచించు, tool వాడు, మళ్ళీ చేయి
def run_agent(question):
    messages = [{"role": "system", "content": "Use the tools when they help."},
                {"role": "user", "content": question}]
    for _ in range(5):                                      # steps సంఖ్యకు పరిమితి పెడుతుంది
        # తర్వాత ఏం చేయాలో model ను అడుగుతుంది
        reply = client.chat.completions.create(model=MODEL, messages=messages, tools=tool_specs).choices[0].message
        # tool అవసరం లేదు అంటే సమాధానం వచ్చేసింది
        if not reply.tool_calls:
            return reply.content                            # చివరి సమాధానం
        messages.append(reply)
        # అడిగిన ప్రతి tool ను run చేసి, result ను తిరిగి పంపిస్తుంది
        for call in reply.tool_calls:
            arguments = json.loads(call.function.arguments or "{}")
            result = TOOLS[call.function.name](**arguments)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    return "Stopped: too many steps"

# రెండు tools అవసరమయ్యే ఒక ప్రశ్నతో try చేస్తుంది
print(run_agent("What is 15% of 240, and what is today's date?"))
