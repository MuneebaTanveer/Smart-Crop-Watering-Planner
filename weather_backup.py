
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

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    weather_data = response.json()

    backup_data = {
        "source": "Open-Meteo API",
        "saved_at": datetime.now().isoformat(),
        "weather": weather_data["current"]
    }

    file_path = Path(__file__).parent / "weather_backup.json"

    with open(file_path, "w") as file:
        json.dump(backup_data, file, indent=4)

    print("Live weather data received!")
    print("Backup saved successfully!")
    print("\nWeather Information:")
    print(backup_data["weather"])

except requests.RequestException as e:
    print("Weather API unavailable:", e)

except (KeyError, ValueError) as e:
    print("Weather data processing error:", e)
