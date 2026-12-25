"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 179: C9. LRU cache తయారు చేయడం

❓ Interview ప్రశ్న: Least Recently Used (LRU) cache ను ఎలా తయారు చేస్తారు?

✅ సమాధానం: items ను వాడిన వరుసలో ఉంచండి. collections.OrderedDict ఇది బాగా చేస్తుంది: ఒక key ను చదివినప్పుడు లేదా రాసినప్పుడల్లా దాన్ని చివరికి జరపండి; capacity దాటితే ముందు ఉన్న item ను (అన్నిటికంటే ఎక్కువ కాలంగా వాడని దాన్ని) తీసేయండి. అప్పుడు get, put రెండూ O(1) సమయంలో run అవుతాయి.

Run చేయడానికి:  python A6_C9_implement_an_lru_cache.py

ఆశించిన output (Expected output):
    -1 1 ['c', 'a']
"""

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)            # ఇప్పుడే వాడినదిగా (most recently used) గుర్తిస్తుంది
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)     # అన్నిటికంటే ఎక్కువ కాలంగా వాడని దాన్ని (least recently used) తీసేస్తుంది

cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")
cache.put("c", 3)                             # "b" ను బయటకు పంపేస్తుంది (evict)
print(cache.get("b"), cache.get("a"), list(cache.data))
