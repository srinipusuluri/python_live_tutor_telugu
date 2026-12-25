"""Python Zero-to-Practice (తెలుగు) | 09 · ఇంపోర్ట్స్ & ప్యాకేజీలు | పాఠం 45: pip install తో packages

pip అంటే Python యొక్క package installer. బయటి వాళ్ళు తయారుచేసిన (third-party) packages ను install చేయడానికి దీన్ని terminal లో లేదా notebook లో వాడతారు, సాధారణంగా python -m pip install package-name అని. Virtual environment ప్రతి project కు కావలసిన packages (dependencies) ను వేరుగా ఉంచడానికి సహాయపడుతుంది.

Play Store నుంచి phone లో app install చేసుకున్నట్టే, pip తో Python లో packages install చేసుకుంటాం.

Run చేయడానికి:  python 09_06_pip_install.py

ఆశించిన output (Expected output):
    Python: 3.x.x
    pip installs packages into a Python environment.
"""

# దీన్ని terminal లో లేదా Colab cell లో run చేయండి:
# python -m pip install pandas

# తర్వాత దాన్ని Python లో import చేయండి:
import sys  # Module ను import చేస్తున్నాం, దాంతో దానిలోని tools వాడుకోవచ్చు
print("Python:", sys.version.split()[0])  # ఈ విలువను output లో చూపిస్తుంది
print("pip installs packages into a Python environment.")  # ఈ విలువను output లో చూపిస్తుంది
