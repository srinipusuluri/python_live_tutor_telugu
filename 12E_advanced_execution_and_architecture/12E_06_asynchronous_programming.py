"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 102: అసింక్ ప్రోగ్రామింగ్ (Asynchronous Programming)

async def ఒక coroutine ను define చేస్తుంది. await ఆ coroutine ను, ఇంకో coroutine పూర్తయ్యే వరకు ఆపి ఉంచుతుంది. ఒక task ఎదురుచూస్తున్నప్పుడు మిగతావి run అవ్వగలవు, అందుకే చాలా network calls ఉన్నప్పుడు ఇది చాలా బాగుంటుంది.

ఉదాహరణకు, hotel లో waiter ఒక table order ను kitchen కు ఇచ్చి, అది తయారయ్యే వరకు నిలబడకుండా ఇంకో table దగ్గరకు వెళ్తారు.

Run చేయడానికి:  python 12E_06_asynchronous_programming.py

ఆశించిన output (Expected output):
    ['A finished', 'B finished', 'C finished']
"""

import asyncio

async def fetch(name, seconds):
    await asyncio.sleep(seconds)           # ఎదురుచూడటం మిగతావాటిని ఆపదు
    return f"{name} finished"

async def main():
    results = await asyncio.gather(        # అన్నింటినీ కలిపి ఒకేసారి run చేస్తుంది
        fetch("A", 0.2), fetch("B", 0.1), fetch("C", 0.05)
    )
    print(results)

asyncio.run(main())   # Tutor page లో దీన్ని ఇలా run చేస్తారు: await main()
