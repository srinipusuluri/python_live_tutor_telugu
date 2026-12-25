"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 101: మల్టీప్రాసెసింగ్ (Multiprocessing)

multiprocessing పనిని వేర్వేరు processes లో నడిపిస్తుంది, కాబట్టి CPU ఎక్కువగా వాడే కోడ్ ఒకేసారి చాలా cores ను వాడుకోగలదు. Pool ఒక function ను చాలా inputs మీద map చేస్తుంది (ప్రతి input కు ఆ function ను run చేస్తుంది).

Run చేయడానికి:  python 12E_05_multiprocessing.py

ఆశించిన output (Expected output):
    [1, 4, 9, 16, 25]
"""

def square(n):
    return n * n

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    try:
        from multiprocessing import Pool
        with Pool(processes=2) as pool:
            results = pool.map(square, numbers)
    except Exception:                  # browsers processes ను మొదలుపెట్టలేవు
        results = list(map(square, numbers))
    print(results)
