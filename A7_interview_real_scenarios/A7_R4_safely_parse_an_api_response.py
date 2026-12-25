"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 184: R4. API response ను సురక్షితంగా parse చేయడం

❓ Interview ప్రశ్న: ఒక API JSON ఇస్తుంది, అందులో కొన్ని fields ఉండకపోవచ్చు. దాన్ని సురక్షితంగా ఎలా చదువుతారు?

✅ సమాధానం: json.loads తో parse చేయండి. తర్వాత optional keys కోసం dict.get() ను default విలువలతో వాడండి, ఒక list ను index చేసే ముందు అది ఖాళీగా ఉందేమో చెక్ చేయండి. తప్పుగా ఉన్న input ను handle చేయడానికి parsing ను try/except json.JSONDecodeError లో పెట్టండి. Structure ను ముందుగానే validate చేస్తే, errors స్పష్టంగా అర్థమవుతాయి.

Run చేయడానికి:  python A7_R4_safely_parse_an_api_response.py

ఆశించిన output (Expected output):
    Dallas n/a
    None
    Invalid JSON: Expecting property name enclosed in double quotes
"""

import json

raw = '{"user": {"name": "Ana", "address": {"city": "Dallas"}}, "orders": []}'
data = json.loads(raw)

address = data.get("user", {}).get("address", {})
print(address.get("city", "unknown"), address.get("zip", "n/a"))

orders = data.get("orders")
print(orders[0] if orders else None)        # index చేసే ముందు list ఖాళీగా ఉందేమో చెక్ చేస్తున్నాం

try:
    json.loads("{bad json}")
except json.JSONDecodeError as err:
    print("Invalid JSON:", err.msg)
