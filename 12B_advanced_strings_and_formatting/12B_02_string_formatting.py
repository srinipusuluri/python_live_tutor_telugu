"""Python Zero-to-Practice (తెలుగు) | 12B · అడ్వాన్స్‌డ్ strings & formatting | పాఠం 71: స్ట్రింగ్ ఫార్మాటింగ్ (String Formatting)

str.format() {} placeholders (ఖాళీ స్థానాలు) ను విలువలతో నింపుతుంది. ఇది positions, names, format specs ను support చేస్తుంది, అన్ని Python 3 versions లో పనిచేస్తుంది.

Run చేయడానికి:  python 12B_02_string_formatting.py

ఆశించిన output (Expected output):
    Maya scored 92
    A before B
    Leo is 15
      87.5%
    Dear Sam, your order 1042 has shipped.
"""

print("{} scored {}".format("Maya", 92))
print("{1} before {0}".format("B", "A"))              # positions (స్థానాలు)
print("{name} is {age}".format(name="Leo", age=15))    # names (పేర్లు)
print("{:>6.1f}%".format(87.456))                      # width (వెడల్పు) + precision (దశాంశ స్థానాలు)

template = "Dear {user}, your order {order_id} has shipped."
print(template.format(user="Sam", order_id=1042))
