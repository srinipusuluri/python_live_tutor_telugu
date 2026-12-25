"""Python Zero-to-Practice (తెలుగు) | 12E · అడ్వాన్స్‌డ్ execution & architecture | పాఠం 103: ఈవెంట్ లూప్స్ (Event Loops)

asyncio event loop coroutines ను schedule చేసి, అవి సిద్ధంగా ఉన్నప్పుడల్లా వాటిని run చేస్తుంది. create_task ఒక coroutine ను background లో మొదలుపెడుతుంది, wait_for ఒక సమయ పరిమితి (time limit) జోడిస్తుంది.

Run చేయడానికి:  python 12E_07_event_loops.py

ఆశించిన output (Expected output):
    Loop running: True
    background ok
    slow_job timed out
"""

import asyncio

async def slow_job():
    await asyncio.sleep(1)
    return "done"

async def main():
    loop = asyncio.get_running_loop()          # ఈ కోడ్ ను run చేస్తున్న loop
    print("Loop running:", loop.is_running())

    task = asyncio.create_task(asyncio.sleep(0.05, result="background ok"))
    print(await task)

    try:
        await asyncio.wait_for(slow_job(), timeout=0.1)
    except asyncio.TimeoutError:
        print("slow_job timed out")

asyncio.run(main())   # Tutor page లో దీన్ని ఇలా run చేస్తారు: await main()
