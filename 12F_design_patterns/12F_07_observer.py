"""Python Zero-to-Practice (తెలుగు) | 12F · డిజైన్ ప్యాటర్న్స్ | పాఠం 116: Observer ప్యాటర్న్

Observer ఒక behavioral pattern. Subscribers గమనిస్తున్న object కు ఏదైనా జరిగినప్పుడు, వారికి ఆటోమేటిక్‌గా తెలియజేయబడుతుంది.

ఉదాహరణకు, YouTube channel కు subscribe చేసినవారికి కొత్త video రాగానే notification వస్తుంది.

Run చేయడానికి:  python 12F_07_observer.py

ఆశించిన output (Expected output):
    Maya got: Python patterns
    Arun got: Python patterns
"""

class Channel:                          # అందరూ గమనిస్తున్న subject
    def __init__(self):
        self.subscribers = []

    def subscribe(self, callback):
        self.subscribers.append(callback)

    def publish(self, video):
        for notify in self.subscribers: # sign up చేసిన అందరికీ తెలియజేస్తుంది
            notify(video)

channel = Channel()
channel.subscribe(lambda v: print(f"Maya got: {v}"))
channel.subscribe(lambda v: print(f"Arun got: {v}"))
channel.publish("Python patterns")
