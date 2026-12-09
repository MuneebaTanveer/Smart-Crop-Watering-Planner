
import pandas as pd
import numpy as np
from pathlib import Path

def analyze_farm_data():

    file_path = Path(__file__).parent / "cleaned_farm_data.csv"

    data = pd.read_csv(file_path)

    data["timestamp"] = pd.to_datetime(data["timestamp"])

    data["soil_moisture"] = pd.to_numeric(
        data["soil_moisture"], errors="coerce"
    )

    data["water_liters"] = pd.to_numeric(
        data["water_liters"], errors="coerce"
    )

    data["runtime_hours"] = pd.to_numeric(
        data["runtime_hours"], errors="coerce"
    )

    print("FARM DATA ANALYSIS")
    print("-------------------------")

    print("\nTotal Records:", len(data))

    print("Total Water Consumption:",
          data["water_liters"].sum(), "Liters")

    print("Total Pump Runtime:",
          round(data["runtime_hours"].sum(), 2), "Hours")

    print("\nAverage Soil Moisture:",
          round(np.mean(data["soil_moisture"]), 2), "%")

    print("\nCROP-WISE ANALYSIS")

    crop_analysis = data.groupby("crop").agg(
        total_water=("water_liters", "sum"),
        average_moisture=("soil_moisture", "mean"),
        total_runtime=("runtime_hours", "sum"),
        total_records=("crop", "count")
    ).round(2)

    print(crop_analysis)

    low_moisture = data[data["soil_moisture"] < 25]

    print("\nLOW SOIL MOISTURE ALERTS")
    print("Records Below 25%:", len(low_moisture))

    daily_usage = data.groupby(
        data["timestamp"].dt.date
    )["water_liters"].sum()

    daily_report = daily_usage.reset_index()
    daily_report.columns = ["date", "total_water_liters"]

    crop_analysis.to_csv("crop_analysis.csv")
    daily_report.to_csv("daily_water_usage.csv", index=False)

    print("\nAnalysis files saved successfully!")
    print("1. crop_analysis.csv")
    print("2. daily_water_usage.csv")


if __name__ == "__main__":
    analyze_farm_data()
