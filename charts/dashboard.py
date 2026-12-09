
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import json
from pathlib import Path

st.set_page_config(
    page_title="Smart Crop Watering Planner",
    page_icon="🌱",
    layout="wide"
)

folder = Path(__file__).parent

st.title("🌱 Smart Crop Watering Planner")
st.write("Monitor crop water usage and compare irrigation costs.")

# Load farm data
data_file = folder / "cleaned_farm_data.csv"

try:
    data = pd.read_csv(data_file)
except FileNotFoundError:
    st.error("Cleaned farm data file not found!")
    st.stop()

# Summary Cards
st.header("Farm Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Records",
    len(data)
)

col2.metric(
    "Total Water Consumption",
    f"{data['water_liters'].sum():,.0f} L"
)

col3.metric(
    "Total Pump Runtime",
    f"{data['runtime_hours'].sum():,.2f} Hours"
)

st.divider()

# Crop Analysis
st.header("Crop-wise Water Consumption")

crop_data = data.groupby("crop")["water_liters"].sum()

fig, ax = plt.subplots()
crop_data.plot(kind="bar", ax=ax)
ax.set_xlabel("Crop")
ax.set_ylabel("Water Consumption (Liters)")
ax.set_title("Crop Water Usage")
st.pyplot(fig)
plt.close(fig)

# Daily Water Usage
st.header("Daily Water Usage")

data["timestamp"] = pd.to_datetime(data["timestamp"])
daily_data = data.groupby(
    data["timestamp"].dt.date
)["water_liters"].sum()

fig, ax = plt.subplots()
daily_data.plot(kind="line", marker="o", ax=ax)
ax.set_xlabel("Date")
ax.set_ylabel("Water (Liters)")
ax.set_title("Daily Water Consumption")
plt.xticks(rotation=45)
st.pyplot(fig)
plt.close(fig)

st.divider()

# Cost Comparison
st.header("Irrigation Cost Comparison")

cost_file = folder / "irrigation_cost_comparison.csv"

if cost_file.exists():
    cost_data = pd.read_csv(cost_file)

    fig, ax = plt.subplots()
    ax.bar(
        cost_data["Irrigation Method"],
        cost_data["Seasonal Cost (Rs)"]
    )
    ax.set_ylabel("Seasonal Cost (Rs)")
    ax.set_title("Diesel vs Solar vs Canal")
    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(cost_data, use_container_width=True)
else:
    st.warning("Cost comparison file not found.")

st.divider()

# CSV Upload
st.header("Upload Farm CSV Data")

uploaded_file = st.file_uploader(
    "Upload your farm CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    uploaded_data = pd.read_csv(uploaded_file)

    st.success("CSV uploaded successfully!")
    st.write("Uploaded Data:")
    st.dataframe(uploaded_data, use_container_width=True)

    st.write("Dataset Summary:")
    st.write(uploaded_data.describe())

# What-If Calculator
st.header("What-If Irrigation Calculator")

water_needed = st.slider(
    "Required Water (Liters)",
    min_value=1000,
    max_value=50000,
    value=10000,
    step=1000
)

diesel_price = st.slider(
    "Diesel Price (Rs per Liter)",
    min_value=100,
    max_value=500,
    value=280
)

diesel_consumption = st.slider(
    "Diesel Consumption per Hour (Liters)",
    min_value=0.5,
    max_value=5.0,
    value=1.5,
    step=0.5
)

pump_flow = st.slider(
    "Pump Water Output per Hour (Liters)",
    min_value=500,
    max_value=10000,
    value=2000,
    step=500
)

irrigation_days = st.slider(
    "Irrigation Days",
    min_value=1,
    max_value=120,
    value=30
)

solar_maintenance = st.slider(
    "Solar Maintenance per Day (Rs)",
    min_value=0,
    max_value=1000,
    value=50
)

canal_cost = st.slider(
    "Canal Cost per Day (Rs)",
    min_value=0,
    max_value=2000,
    value=200
)

pumping_hours = water_needed / pump_flow

diesel_cost = (
    pumping_hours *
    diesel_consumption *
    diesel_price *
    irrigation_days
)

solar_cost = solar_maintenance * irrigation_days

canal_total_cost = canal_cost * irrigation_days

st.subheader("Estimated Seasonal Costs")

col1, col2, col3 = st.columns(3)

col1.metric("Diesel Cost", f"Rs. {diesel_cost:,.0f}")
col2.metric("Solar Cost", f"Rs. {solar_cost:,.0f}")
col3.metric("Canal Cost", f"Rs. {canal_total_cost:,.0f}")

st.info(
    f"Estimated pumping time: {pumping_hours:.2f} hours per irrigation day."
)

st.success(
    f"Estimated solar savings compared to diesel: "
    f"Rs. {diesel_cost - solar_cost:,.0f}"
)

# Weather Information
st.divider()
st.header("Weather Information")

weather_file = folder / "weather_backup.json"

if weather_file.exists():
    with open(weather_file, "r") as file:
        weather = json.load(file)

    weather_info = weather["weather"]

    st.write("Data Source:", weather.get("source", "Unknown"))
    st.write("Saved At:", weather.get("saved_at", "Unknown"))

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Temperature",
        f"{weather_info.get('temperature_2m', 'N/A')} °C"
    )

    col2.metric(
        "Humidity",
        f"{weather_info.get('relative_humidity_2m', 'N/A')} %"
    )

    col3.metric(
        "Wind Speed",
        f"{weather_info.get('wind_speed_10m', 'N/A')} km/h"
    )
else:
    st.warning("Weather backup not available.")

st.caption("Smart Crop Watering Planner - Educational Project")
