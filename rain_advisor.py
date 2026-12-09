
import requests
import pandas as pd

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 29.3956,
    "longitude": 71.6836,
    "daily": "precipitation_sum,precipitation_probability_max",
    "forecast_days": 3,
    "timezone": "auto"
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    weather = response.json()

    forecast = pd.DataFrame({
        "Date": weather["daily"]["time"],
        "Rainfall (mm)": weather["daily"]["precipitation_sum"],
        "Rain Probability (%)": weather["daily"]["precipitation_probability_max"]
    })

    print("3-DAY RAIN FORECAST")
    print("----------------------------")
    print(forecast.to_string(index=False))

    print("\nSMART WATERING RECOMMENDATION")
    print("----------------------------")

    for _, row in forecast.iterrows():

        if row["Rain Probability (%)"] >= 60 and row["Rainfall (mm)"] >= 2:
            recommendation = "Delay irrigation - Rain expected"

        else:
            recommendation = "Check soil moisture before irrigation"

        print(row["Date"], ":", recommendation)

except requests.RequestException as error:
    print("Weather API unavailable:", error)

except (KeyError, ValueError) as error:
    print("Unable to process weather forecast:", error)
