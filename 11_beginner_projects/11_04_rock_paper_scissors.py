"""Python Zero-to-Practice (తెలుగు) | 11 · ప్రారంభ ప్రాజెక్టులు | పాఠం 56: రాయి కాగితం కత్తెర (Rock Paper Scissors)

Computer తో ఈ ప్రసిద్ధ ఆట ఆడదాం. Computer ఒక random ఎంపిక చేస్తుంది; మీ ఎంపికను దానితో పోల్చి మీరు గెలిచారా, ఓడారా, లేక tie (సమానం) అయిందా అని నిర్ణయిస్తుంది.

Run చేయడానికి:  python 11_04_rock_paper_scissors.py

ఆశించిన output (Expected output):
    ఉదాహరణ (Example): Choose rock, paper, or scissors: rock
    Computer chose: scissors
    You win!
"""

# random వల్ల computer తన సొంత ఎంపిక చేసుకోగలుగుతుంది
import random

# అనుమతించిన మూడు moves మాత్రమే
choices = ["rock", "paper", "scissors"]
# strip() అదనపు spaces ను తీసేస్తుంది, lower() capital letters ను పట్టించుకోకుండా చేస్తుంది
player = input("Choose rock, paper, or scissors: ").strip().lower()
# Computer list నుండి ఒక item ను ఎంచుకుంటుంది
computer = random.choice(choices)
print("Computer chose:", computer)

# ముందుగా, సరైన move కానిది ఏదైనా తిరస్కరిస్తుంది
if player not in choices:
    print("Please choose rock, paper, or scissors.")
# రెండు వైపులా ఒకే move అయితే tie
elif player == computer:
    print("It's a tie!")
# ఆడే వ్యక్తి computer ను ఓడించగల మూడు మార్గాలు ఇవే
elif ((player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper")):
    print("You win!")
# మిగిలిన ప్రతి సందర్భంలో computer గెలుస్తుంది
else:
    print("Computer wins!")
