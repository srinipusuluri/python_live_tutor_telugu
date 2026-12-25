"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 3 – Interview ప్రశ్నలు · క్లిష్టం (10) | పాఠం 173: C3. Metaclasses

❓ Interview ప్రశ్న: metaclass అంటే ఏమిటి?

✅ సమాధానం: classes కూడా objects యే; metaclass అంటే ఒక class యొక్క class. default గా అది type. metaclasses తో class తయారయ్యే విధానాన్ని మన అవసరానికి తగ్గట్టు మార్చవచ్చు, ఉదాహరణకు plugins ను నమోదు (register) చేయడానికి లేదా నియమాలు అమలు చేయడానికి. ఇవి శక్తివంతమైనవి కానీ అరుదుగా అవసరం; class decorators, __init_subclass__ సులభమైన ప్రత్యామ్నాయాలు.

Run చేయడానికి:  python A6_C3_metaclasses.py

ఆశించిన output (Expected output):
    Woof type
    True
"""

Dog = type("Dog", (object,), {"sound": "Woof", "speak": lambda self: self.sound})
print(Dog().speak(), type(Dog).__name__)

class Meta(type):
    def __new__(mcs, name, bases, namespace):
        namespace["registered"] = True      # ప్రతి class కు ఏదో ఒకటి జోడిస్తుంది
        return super().__new__(mcs, name, bases, namespace)

class Plugin(metaclass=Meta):
    pass

print(Plugin.registered)
