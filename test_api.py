
import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 29.3956,
    "longitude": 71.6836,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "timezone": "auto"
}

response = requests.get(url, params=params)

data = response.json()

print("Weather Data")
print("Temperature:", data["current"]["temperature_2m"], "°C")
print("Humidity:", data["current"]["relative_humidity_2m"], "%")
print("Wind Speed:", data["current"]["wind_speed_10m"], "km/h")
