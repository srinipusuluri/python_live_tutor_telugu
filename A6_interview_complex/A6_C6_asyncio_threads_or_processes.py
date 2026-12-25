"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 176: C6. asyncio, threads లేదా processes?

❓ Interview ప్రశ్న: asyncio, threading, multiprocessing ను ఎప్పుడు వాడతారు?

✅ సమాధానం: చాలా ఎక్కువ I/O ఎదురుచూపులు (web requests, sockets) ఉన్నప్పుడు asyncio వాడండి; ఇది ఒకే thread తో, await దగ్గర పనులు మార్చుకుంటూ (cooperative switching) నడుస్తుంది. blocking libraries తో I/O-bound పనులకు threading వాడండి. CPU-bound పనులకు multiprocessing వాడండి, ఎందుకంటే ప్రతి process కు సొంత interpreter, సొంత GIL ఉంటాయి. సరిపోయే వాటిలో అన్నిటికంటే సులభమైన tool ను ఎంచుకోండి.

Run చేయడానికి:  python A6_C6_asyncio_threads_or_processes.py

ఆశించిన output (Expected output):
    ['response 1', 'response 2', 'response 3']
"""

import asyncio

async def call_api(n):
    await asyncio.sleep(0.01 * (4 - n))      # network కోసం ఎదురుచూస్తున్నట్టు నటిస్తుంది
    return f"response {n}"

async def main():
    results = await asyncio.gather(*(call_api(n) for n in range(1, 4)))
    print(results)       # results, calls చేసిన వరుసలోనే ఉంటాయి

asyncio.run(main())   # Tutor page లో దీన్ని ఇలా run చేస్తారు: await main()
