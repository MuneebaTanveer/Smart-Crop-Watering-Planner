
import requests
import json
from pathlib import Path
from datetime import datetime

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 29.3956,
    "longitude": 71.6836,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "timezone": "auto"
}

backup_file = Path(__file__).parent / "weather_backup.json"

backup_data = None
data_source = None

try:
    response = requests.get(url, params=params, timeout=5)
    response.raise_for_status()

    weather_data = response.json()["current"]

    backup_data = {
        "source": "Open-Meteo API",
        "saved_at": datetime.now().isoformat(),
        "weather": weather_data
    }

    with open(backup_file, "w") as file:
        json.dump(backup_data, file, indent=4)

    data_source = "Live API"
    print("Live weather data received!")

except (requests.RequestException, KeyError, ValueError):
    print("API unavailable! Loading offline backup...")

    try:
        with open(backup_file, "r") as file:
            backup_data = json.load(file)

        data_source = "Offline Cache"
        print("Offline backup loaded successfully!")

    except (FileNotFoundError, json.JSONDecodeError):
        print("Error: No valid backup file available!")

if backup_data:
    print("\nWeather Information:")
    print(backup_data["weather"])
    print("\nData Source:", data_source)
