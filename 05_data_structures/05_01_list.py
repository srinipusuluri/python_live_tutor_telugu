"""Python Zero-to-Practice (తెలుగు) | 05 · డేటా స్ట్రక్చర్లు | పాఠం 18: జాబితా (List)

List అంటే క్రమంగా (ordered) ఉండే, మార్చగలిగే (mutable) collection. ఇందులో ఒకే విలువ చాలాసార్లు ఉండవచ్చు, వేర్వేరు data types కూడా ఉండవచ్చు.

Square brackets [ ] వాడండి. Items ను వాటి index తో తీసుకోండి; index 0 నుండి మొదలవుతుంది. ఉదాహరణ: ["Hyderabad", "Vijayawada", "Warangal"] లో index 0 అంటే "Hyderabad".

Run చేయడానికి:  python 05_01_list.py

ఆశించిన output (Expected output):
    ['apple', 'blueberry', 'mango', 'orange']
    First: apple
"""

fruits = ["apple", "banana", "mango"]  # fruits కు ఒక విలువ ఇస్తున్నాం
fruits.append("orange")  # ఈ పని చేయడానికి method ను call చేస్తున్నాం
fruits[1] = "blueberry"  # fruits[1] కు ఒక విలువ ఇస్తున్నాం
print(fruits)  # ఈ విలువను output లో చూపిస్తుంది
print("First:", fruits[0])  # ఈ విలువను output లో చూపిస్తుంది
