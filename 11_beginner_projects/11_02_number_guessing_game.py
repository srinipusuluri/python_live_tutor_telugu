"""Python Zero-to-Practice (తెలుగు) | 11 · ప్రారంభ ప్రాజెక్టులు | పాఠం 54: సంఖ్య ఊహించే ఆట (Number Guessing Game)

Computer ఒక రహస్య సంఖ్యను ఎంచుకుంటుంది. సమాధానం సరిగ్గా వచ్చే వరకు ఆడే వ్యక్తి మళ్ళీ మళ్ళీ ఊహిస్తూ (guess చేస్తూ) ఉంటారు. Program "ఇంకా ఎక్కువ / ఇంకా తక్కువ" (higher/lower) అని hints ఇస్తుంది, ఎన్ని ప్రయత్నాలు (attempts) చేశారో లెక్కపెడుతుంది.

Run చేయడానికి:  python 11_02_number_guessing_game.py

ఆశించిన output (Expected output):
    ఉదాహరణ (Example interaction): I picked a number from 1 to 20.
    Your guess: 10
    Too low. Try again!
    Your guess: 15
    Correct! You needed 2 attempt(s).
"""

# random వల్ల computer ఒక సంఖ్యను ఎంచుకోగలుగుతుంది
import random

# 1 నుండి 20 వరకు ఒక పూర్ణ సంఖ్యను ఎంచుకుంటుంది (రెండు చివర్లూ కలిపి)
secret_number = random.randint(1, 20)
# ఆడే వ్యక్తి ఎన్నిసార్లు guess చేశారో లెక్కపెడుతుంది
attempts = 0
print("I picked a number from 1 to 20.")

# సరిగ్గా guess చేసే వరకు అడుగుతూనే ఉంటుంది
while True:
    # Guess ను చదివి, text ను పూర్ణ సంఖ్యగా మారుస్తుంది
    guess = int(input("Your guess: "))
    # Guess count కి 1 కలుపుతుంది
    attempts += 1
    # Guess ను రహస్య సంఖ్యతో పోల్చి hint ఇస్తుంది
    if guess < secret_number:
        print("Too low. Try again!")
    elif guess > secret_number:
        print("Too high. Try again!")
    # తక్కువా కాదు, ఎక్కువా కాదు, కాబట్టి guess సరైనది
    else:
        print(f"Correct! You needed {attempts} attempt(s).")
        # break loop నుండి బయటకు తీసుకువస్తుంది, దాంతో ఆట ముగుస్తుంది
        break
