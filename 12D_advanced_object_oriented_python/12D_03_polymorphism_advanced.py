"""Python Zero-to-Practice (తెలుగు) | 12D · అడ్వాన్స్‌డ్ OOP | పాఠం 89: పాలిమార్ఫిజం లోతుగా (Polymorphism, advanced)

వేర్వేరు classes ఒకే method పేరును అందించవచ్చు, కాబట్టి ఒకే కోడ్ అన్నింటితోనూ పనిచేస్తుంది. Python లో ఇది object type ను బట్టి కాదు, దాని ప్రవర్తనను (behavior) బట్టి పనిచేస్తుంది. దీన్ని duck typing అంటారు.

ఉదాహరణకు, Hyderabad లోని ఒక దుకాణంలో card తో గానీ, cash తో గానీ చెల్లించవచ్చు. 'చెల్లించు' అనే పని ఒకటే, కానీ ఒక్కో పద్ధతిలో ఒక్కోలా జరుగుతుంది.

Run చేయడానికి:  python 12D_03_polymorphism_advanced.py

ఆశించిన output (Expected output):
    Charged 25 to card
    Sent 25 via PayPal
    Collected 25 in cash
"""

class Card:                                   # చెల్లించే ఒక పద్ధతి
    def pay(self, amount):                    # ప్రతి class లోనూ ఇదే method పేరు
        return f"Charged {amount} to card"    # card ఇచ్చే message

class PayPal:                                 # చెల్లించే మరో పద్ధతి
    def pay(self, amount):                    # అదే పేరు, అవే parameters
        return f"Sent {amount} via PayPal"    # PayPal ఇచ్చే message

class Cash:                                   # చెల్లించే మూడో పద్ధతి
    def pay(self, amount):                    # మళ్ళీ అదే పేరు, అవే parameters
        return f"Collected {amount} in cash"  # cash ఇచ్చే message

def checkout(method, amount):                 # pay() ఉన్న ఏ object నైనా తీసుకుంటుంది
    print(method.pay(amount))                 # ఏం జరగాలో object నిర్ణయిస్తుంది

for method in (Card(), PayPal(), Cash()):     # మూడు వేర్వేరు objects మీద loop
    checkout(method, 25)                      # ఒకే call, వేర్వేరు ఫలితం
