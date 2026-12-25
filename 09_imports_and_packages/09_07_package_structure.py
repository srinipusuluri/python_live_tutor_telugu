"""Python Zero-to-Practice (తెలుగు) | 09 · ఇంపోర్ట్స్ & ప్యాకేజీలు | పాఠం 46: ప్యాకేజీ నిర్మాణం (Package structure)

Package అంటే Python modules ను folders లో ఒక క్రమంలో సర్దే పద్ధతి. సాధారణంగా ఒక project లో మళ్ళీ వాడుకునే కోడ్, tests, configuration, application మొదలయ్యే files (entry points) వేర్వేరుగా ఉంటాయి. __init__.py ఒక folder ను regular package అని గుర్తు పెట్టగలదు, package initialization (package load అయినప్పుడు జరిగే setup) ను కూడా define చేయగలదు.

బీరువాలో అరలు లాగా అనుకోండి: ప్రతి అరలో ఒకే రకమైన వస్తువులు పెడితే, కావలసింది వెంటనే దొరుకుతుంది.

Run చేయడానికి:  python 09_07_package_structure.py

ఆశించిన output (Expected output):
    One project, organized modules and packages.
"""

# ఒక project layout ఉదాహరణ (text గా చూపిస్తున్నాం):
# my_project/
#   app.py
#   helpers/
#     __init__.py
#     text_tools.py
#   tests/
#     test_text_tools.py

print("One project, organized modules and packages.")  # ఈ విలువను output లో చూపిస్తుంది
