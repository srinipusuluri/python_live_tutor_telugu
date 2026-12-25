"""Python Zero-to-Practice (తెలుగు) | 11 · ప్రారంభ ప్రాజెక్టులు | పాఠం 59: యూనిట్ కన్వర్టర్ (Unit Converter)

దూరాలను kilometers మరియు miles మధ్య మార్చుదాం. Program ఒక విలువను, ఏ వైపుకు మార్చాలో (direction) అడుగుతుంది, తర్వాత ఒక function మరియు ఒక conversion factor (మార్చడానికి గుణించే సంఖ్య) తో ఫలితాన్ని లెక్కిస్తుంది.

ఉదాహరణకు, Hyderabad నుండి Vijayawada దూరం km లో తెలిస్తే, అది miles లో ఎంతో ఈ program చెబుతుంది.

Run చేయడానికి:  python 11_07_unit_converter.py

ఆశించిన output (Expected output):
    ఉదాహరణ (Example): Enter distance: 5
    Convert to (km or mi): km
    Converted distance: 3.11 miles
"""

# మీరు ఎంచుకున్న direction లో దూరాన్ని మార్చే function
def convert_distance(value, direction):
    if direction == "km":
        return value * 0.621371  # kilometers నుండి miles కి
    elif direction == "mi":
        return value / 0.621371  # miles నుండి kilometers కి
    # వేరే ఏ direction అయినా None (ఫలితం లేదు అని అర్థం) return చేస్తుంది
    else:
        return None

# దూరాన్ని దశాంశ సంఖ్యగా చదువుతుంది
value = float(input("Enter distance: "))
# సమాధానాన్ని శుభ్రం చేస్తుంది, దాంతో ' KM ' కూడా 'km' గానే లెక్కలోకి వస్తుంది
direction = input("Convert to (km or mi): ").strip().lower()
# Function ను call చేసి, దాని సమాధానాన్ని దాచుకుంటుంది
result = convert_distance(value, direction)

# ఫలితం లేదు అంటే direction km గానీ mi గానీ కాదు
if result is None:
    print("Choose km or mi.")
else:
    # సమాధానానికి సరిపోయే unit పేరును ఎంచుకుంటుంది
    unit = "miles" if direction == "km" else "kilometers"
    # round(result, 2) రెండు దశాంశ స్థానాలు ఉంచుతుంది
    print(f"Converted distance: {round(result, 2)} {unit}")
