"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · నిజ జీవిత సందర్భాలు (10) | పాఠం 189: R9. Production లో logging

❓ Interview ప్రశ్న: Production లో print() బదులు logging module ఎందుకు వాడాలి?

✅ సమాధానం: logging లో ఇవన్నీ ఉంటాయి:

• severity levels (DEBUG, INFO, WARNING, ERROR)
• timestamps, formatting
• ఒకేసారి చాలా గమ్యాలు (console, files, services)
• code మార్చకుండానే on లేదా off చేసే వీలు

print() లో ఇవేవీ ఉండవు, దాని output ను filter చేయడం లేదా వేరే చోటికి పంపడం (route చేయడం) కష్టం.

Run చేయడానికి:  python A7_R9_logging_in_production.py

ఆశించిన output (Expected output):
    INFO | Processing order 101
    INFO | Processing order 102
    ERROR | Invalid quantity 0 for order 102
"""

import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO,
                    format="%(levelname)s | %(message)s", force=True)
log = logging.getLogger("orders")

def process(order_id, quantity):
    log.info("Processing order %s", order_id)
    if quantity <= 0:
        log.error("Invalid quantity %s for order %s", quantity, order_id)
        return False
    log.debug("this DEBUG line is hidden at INFO level")
    return True

process(101, 2)
process(102, 0)
