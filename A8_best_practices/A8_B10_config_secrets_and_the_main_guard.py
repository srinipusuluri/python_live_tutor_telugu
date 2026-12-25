"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 4 – Python మంచి పద్ధతులు (10) | పాఠం 200: B10. Config, secrets, main guard

✅ మంచి పద్ధతి: secrets ను (API keys, passwords) మీ code లో పెట్టకండి. వాటిని environment variables నుంచి చదవండి, నిజమైన keys Git లోకి వెళ్ళకుండా చూసుకోండి (.gitignore, ఒక .env file వాడండి). Start-up code ను if __name__ == '__main__': లోపల పెట్టండి, అప్పుడు ఆ file ను import చేసినప్పుడు అది run అవ్వదు.

అలాగే ఒక virtual environment లో పని చేయండి (python -m venv .venv), మీ packages ను requirements.txt లో రాయండి.

Run చేయడానికి:  python A8_B10_config_secrets_and_the_main_guard.py

ఆశించిన output (Expected output):
    MY_API_KEY is not set: set it in your environment, not in the code.
    debug: False | timeout: 10
"""

import os

def load_settings():
    """Read configuration from the environment, with safe defaults."""
    return {
        "api_key": os.getenv("MY_API_KEY"),               # దీన్ని ఎప్పుడూ code లో నేరుగా రాయకండి (hard-code చేయకండి)
        "debug": os.getenv("DEBUG", "false").lower() == "true",
        "timeout": int(os.getenv("TIMEOUT_SECONDS", "10")),
    }

def main():
    settings = load_settings()
    if settings["api_key"] is None:
        print("MY_API_KEY is not set: set it in your environment, not in the code.")
    print("debug:", settings["debug"], "| timeout:", settings["timeout"])

if __name__ == "__main__":      # file ను నేరుగా run చేసినప్పుడు మాత్రమే run అవుతుంది, import చేసినప్పుడు కాదు
    main()
