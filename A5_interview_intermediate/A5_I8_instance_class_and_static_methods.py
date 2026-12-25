"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · మధ్యస్థం (10) | పాఠం 168: I8. Instance, class, static methods

❓ Interview ప్రశ్న: instance method, class method, static method మధ్య తేడా ఏమిటి?

✅ సమాధానం: instance method కు self వస్తుంది, అది ఒక object తో పనిచేస్తుంది. class method (@classmethod) కు cls వస్తుంది, అది class తో పనిచేస్తుంది; తరచుగా object తయారు చేసే మరో మార్గంగా (alternative constructor) వాడతారు. static method (@staticmethod) కు ఈ రెండూ రావు; కోడ్ ను చక్కగా సర్దడానికి class లోపల పెట్టిన మామూలు function మాత్రమే.

Run చేయడానికి:  python A5_I8_instance_class_and_static_methods.py

ఆశించిన output (Expected output):
    8-inch pizza False 1
"""

class Pizza:
    count = 0
    def __init__(self, size):
        self.size = size
        Pizza.count += 1
    def describe(self):                  # ఇది instance method
        return f"{self.size}-inch pizza"
    @classmethod
    def small(cls):                      # object తయారు చేసే మరో మార్గం (alternative constructor)
        return cls(8)
    @staticmethod
    def is_valid_size(n):                # utility, దీనికి object అవసరం లేదు
        return 6 <= n <= 18

p = Pizza.small()
print(p.describe(), Pizza.is_valid_size(20), Pizza.count)
