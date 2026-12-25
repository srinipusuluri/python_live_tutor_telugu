"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 1 – Python ప్రాజెక్టులు (1–10) | పాఠం 125: 05. వాతావరణ సమాచారం App (Weather Information App)

ఉచిత Open-Meteo service తో ఏ నగరానికైనా ప్రస్తుత వాతావరణం తెలుసుకోండి. దీనికి API key అవసరం లేదు. "Tokyo" బదులు "Hyderabad" అని పెట్టి కూడా run చేసి చూడండి.

Run చేయడానికి:  python A1_05_weather_information_app.py

ఆశించిన output (Expected output):
    Example output:
    Tokyo, Tokyo (Japan): 12.4°C, Wind speed: 7.8 km/h (Updated: 2026-12-13T15:00)
"""

# pip install requests
# Open-Meteo వాడుతుంది: ఉచితం, API key అవసరం లేదు
# requests web services ను call చేస్తుంది
import requests

def get_weather_open_meteo(city_name):
    # Step 1: ఉచిత geocoding service తో నగరం పేరును coordinates (latitude & longitude) గా మారుస్తుంది
    geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"
    geo_response = requests.get(geocode_url, timeout=10)
    geo_response.raise_for_status()
    geo_data = geo_response.json()

    # results లేకపోతే ఆ నగరం పేరు దొరకలేదని అర్థం
    if not geo_data.get("results"):
        return f"Could not find coordinates for city: {city_name}"

    # మొదటి match తీసుకుని దాని స్థానం, పేరు చదువుతుంది
    location = geo_data["results"][0]
    lat = location["latitude"]
    lon = location["longitude"]
    resolved_name = f"{location['name']}, {location.get('admin1', '')} ({location.get('country', '')})"

    # Step 2: ఈ coordinates దగ్గర వాతావరణం కోసం Open-Meteo ను అడుగుతుంది
    weather_url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true"
    }
    weather_response = requests.get(weather_url, params=params, timeout=10)
    weather_response.raise_for_status()
    weather_data = weather_response.json()

    current = weather_data["current_weather"]

    # మనం చూపించాలనుకున్న విలువలు మాత్రమే ఉంచుతుంది
    return {
        "city": resolved_name,
        "temp": current["temperature"],
        "windspeed": current["windspeed"],
        "time": current["time"]
    }

# వేరే నగరం కోసం code run చేయండి (ఉదా., Tokyo)
try:
    weather = get_weather_open_meteo("Tokyo")
    # dictionary వస్తే success, string వస్తే అది error message
    if isinstance(weather, dict):
        print(f"{weather['city']}: {weather['temp']}°C, Wind speed: {weather['windspeed']} km/h (Updated: {weather['time']})")
    else:
        print(weather)
except Exception as e:
    print(f"An error occurred: {e}")
