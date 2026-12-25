# 11 · ప్రారంభ ప్రాజెక్టులు (11 · Beginner projects)

[Python Zero-to-Practice తెలుగు](https://srinipusuluri.github.io/python_live_tutor_telugu/) లోని **11 · ప్రారంభ ప్రాజెక్టులు** భాగానికి run చేయగల source code ఇది. Tutor లోని ప్రతి పాఠం ఇక్కడ ఒక `.py` file.

| File | పాఠం | కావలసినవి |
|---|---|---|
| `11_01_password_generator.py` | పాస్‌వర్డ్ జనరేటర్ (Password Generator) | input |
| `11_02_number_guessing_game.py` | సంఖ్య ఊహించే ఆట (Number Guessing Game) | input |
| `11_03_dice_roller.py` | పాచికలు వేయడం (Dice Roller) | input |
| `11_04_rock_paper_scissors.py` | రాయి కాగితం కత్తెర (Rock Paper Scissors) | input |
| `11_05_simple_calculator.py` | సాధారణ కాలిక్యులేటర్ (Simple Calculator) | input |
| `11_06_countdown_timer.py` | కౌంట్‌డౌన్ టైమర్ (Countdown Timer) | input |
| `11_07_unit_converter.py` | యూనిట్ కన్వర్టర్ (Unit Converter) | input |

ప్రతి file పైభాగంలోని docstring లో పాఠం వివరణ, **ఆశించిన output** ఉంటాయి.

అదనపు packages అవసరం లేదు, Python 3.8 లేదా కొత్త version చాలు.

**Input అడిగే ప్రాజెక్టులు:** ఇవి terminal లో మీ సమాధానాల కోసం ఆగుతాయి. Browser లో అయితే కోడ్ కింద ఉన్న input boxes లో విలువలు మార్చి Run నొక్కండి.

---

## 1. మీ computer లో run చేయండి (terminal)

1. Python ఉందో చూడండి: `python --version` (లేదా `python3 --version`). లేకపోతే <https://www.python.org/downloads/> నుంచి install చేయండి.
2. కోడ్ తెచ్చుకోండి:
   ```bash
   git clone https://github.com/srinipusuluri/python_live_tutor_telugu.git
   cd python_live_tutor_telugu/11_beginner_projects
   ```
3. ఒక పాఠం run చేయండి:
   ```bash
   python 11_01_password_generator.py        # macOS/Linux లో అవసరమైతే python3 వాడండి
   ```

## 2. VS Code లో run చేయండి

1. [VS Code](https://code.visualstudio.com/) install చేసి, Extensions (`Ctrl+Shift+X`) నుంచి Microsoft **Python** extension జోడించండి.
2. **File → Open Folder…** తో `python_live_tutor_telugu/11_beginner_projects` folder తెరవండి.
3. ఒక పాఠం file తెరిచి, పైన కుడివైపు **▶ Run Python File** నొక్కండి. Output **Terminal** లో కనిపిస్తుంది.

## 3. Google Colab లో run చేయండి

1. <https://colab.research.google.com> లో **New notebook** నొక్కండి.
2. GitHub లో ఒక పాఠం file తెరిచి, కోడ్ copy చేసి ఒక code cell లో paste చేయండి. Packages కావాలంటే ముందు `!pip install <package>` run చేయండి.
3. `Shift+Enter` నొక్కండి. Output cell కింద కనిపిస్తుంది.

---

## మీరే ప్రయత్నించండి

ఒక విలువను మార్చి, save చేసి, file ను మళ్ళీ run చేయండి. ఏం మారిందో గమనించండి.
