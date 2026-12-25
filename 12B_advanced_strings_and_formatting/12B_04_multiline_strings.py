"""Python Zero-to-Practice (తెలుగు) | 12B · అడ్వాన్స్‌డ్ strings & formatting | పాఠం 73: అనేక లైన్ల స్ట్రింగ్స్ (Multiline Strings)

Triple quotes (\"\"\") వల్ల ఒక string అనేక lines వరకు ఉండొచ్చు, line breaks అలాగే ఉంటాయి. Messages, SQL, docstrings కోసం వీటిని తరచుగా వాడతారు.

Run చేయడానికి:  python 12B_04_multiline_strings.py

ఆశించిన output (Expected output):
    Hello team,
    The report is ready.
    Thanks!
    3 lines
    SELECT name, score
    FROM students
    WHERE score > 80
"""

message = """Hello team,
The report is ready.
Thanks!"""
print(message)
print(len(message.splitlines()), "lines")

query = """
SELECT name, score
FROM students
WHERE score > 80
""".strip()
print(query)
