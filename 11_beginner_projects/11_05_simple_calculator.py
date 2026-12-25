"""Python Zero-to-Practice (తెలుగు) | 11 · ప్రారంభ ప్రాజెక్టులు | పాఠం 57: సాధారణ కాలిక్యులేటర్ (Simple Calculator)

రెండు సంఖ్యలు, ఒక operator (+, -, *, / లాంటి గుర్తు) తీసుకునే calculator ను తయారుచేద్దాం. ఎంచుకున్న లెక్కను ఒక function చేస్తుంది, సున్నాతో భాగించడం (division by zero) ను సురక్షితంగా handle చేస్తుంది.

Run చేయడానికి:  python 11_05_simple_calculator.py

ఆశించిన output (Expected output):
    ఉదాహరణ (Example): First number: 12
    Operator (+, -, *, /): *
    Second number: 3
    Result: 36.0
"""

# ఒక function: దానికి రెండు సంఖ్యలు, ఒక operator ఇస్తే, సమాధానం తిరిగి వస్తుంది
def calculate(first, operator, second):
    # ఏ operator type చేశారో check చేసి, ఆ లెక్క చేస్తుంది
    if operator == "+":
        return first + second
    elif operator == "-":
        return first - second
    elif operator == "*":
        return first * second
    elif operator == "/":
        # సున్నాతో భాగిస్తే error వస్తుంది, కాబట్టి ముందే దాన్ని check చేస్తుంది
        if second == 0:
            return "Cannot divide by zero."
        return first / second
    # Operator + - * / లో ఏదీ కాదు
    else:
        return "Unknown operator."

# float() వల్ల 2.5 లాంటి దశాంశ సంఖ్యలు కూడా ఇవ్వొచ్చు
first = float(input("First number: "))
# strip() పొరపాటున వచ్చిన spaces ను తీసేస్తుంది
operator = input("Operator (+, -, *, /): ").strip()
second = float(input("Second number: "))
# Function ను call చేసి, అది return చేసినదాన్ని చూపిస్తుంది
print("Result:", calculate(first, operator, second))
