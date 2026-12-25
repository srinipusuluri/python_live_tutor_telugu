"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 118: Command ప్యాటర్న్

Command ఒక behavioral pattern. ఒక పనిని (action) ఒక object గా మారుస్తుంది, కాబట్టి దాన్ని దాచుకోవచ్చు (store), వరుసలో పెట్టవచ్చు (queue), లేదా వెనక్కి తీసుకోవచ్చు (undo).

Run చేయడానికి:  python 12F_09_command.py

ఆశించిన output (Expected output):
    ['Hello', 'World']
    ['Hello']
"""

class AddText:                          # ఒక action, దానికి సొంత undo తో
    def __init__(self, doc, text):
        self.doc, self.text = doc, text

    def execute(self):
        self.doc.append(self.text)

    def undo(self):
        self.doc.pop()

document, history = [], []
for word in ["Hello", "World"]:
    command = AddText(document, word)
    command.execute()
    history.append(command)             # undo కోసం దీన్ని గుర్తుపెట్టుకుంటుంది

print(document)
history.pop().undo()                    # చివరి action ను undo చేస్తుంది
print(document)
