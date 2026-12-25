"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 97: ఎర్రర్ల నిర్వహణ (Exception Handling)

Custom exceptions (మనమే తయారుచేసుకునే errors) వల్ల errors కు అర్థవంతమైన పేర్లు వస్తాయి. ఏదైనా సమస్య ఉందని తెలియజేయడానికి raise వాడండి, దాన్ని handle చేయడానికి try/except వాడండి, ఎప్పుడూ తప్పకుండా జరగాల్సిన cleanup కోసం finally వాడండి.

ఉదాహరణకు, Ravi account లో 100 ఉండి, 150 తీయాలనుకుంటే InsufficientFundsError అనే పేరు చూడగానే సమస్య ఏమిటో వెంటనే అర్థమవుతుంది.

Run చేయడానికి:  python 12E_01_exception_handling.py

ఆశించిన output (Expected output):
    70
    Blocked: Need 50 more
    Transaction finished
    Bad number: invalid literal for int() with base 10: 'abc'
"""

class InsufficientFundsError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(f"Need {amount - balance} more")
    return balance - amount

try:
    print(withdraw(100, 30))
    print(withdraw(100, 150))
except InsufficientFundsError as err:
    print("Blocked:", err)
finally:
    print("Transaction finished")

try:
    int("abc")
except ValueError as err:
    raise_msg = f"Bad number: {err}"
print(raise_msg)
