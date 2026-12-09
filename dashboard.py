
import streamlit as st
import pandas as pd
import requests
import json
from pathlib import Path
from datetime import date
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Smart Crop Watering Planner",
    page_icon="🌱",
    layout="wide"
)

folder = Path(__file__).parent

st.title("🌱 Smart Crop Watering Planner")
st.write("Monitor farm water usage, weather conditions and irrigation costs.")

# LOAD PROJECT DATA

def load_csv(filename):
    file_path = folder / filename
    if file_path.exists():
        return pd.read_csv(file_path)
    return pd.DataFrame()

farm_data = load_csv("cleaned_farm_data.csv")
crop_data = load_csv("crop_analysis.csv")
daily_data = load_csv("daily_water_usage.csv")
cost_data = load_csv("irrigation_cost_comparison.csv")
deficit_data = load_csv("water_deficit_report.csv")

# FARM SUMMARY

st.header("🌾 Farm Summary")

if not farm_data.empty:
    total_records = len(farm_data)
    total_water = farm_data["water_liters"].sum()
    total_runtime = farm_data["runtime_hours"].sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Records", f"{total_records}")
    col2.metric("Total Water Used", f"{total_water:,.0f} L")
    col3.metric("Pump Runtime", f"{total_runtime:,.2f} Hours")
else:
    st.warning("Cleaned farm data file is missing or empty.")

# DATA HEALTH REPORT

st.divider()
st.header("📊 Data Health Report")

original_file = folder / "farm_data.csv"
regex_file = folder / "regex_validated_data.csv"
cleaned_file = folder / "cleaned_farm_data.csv"
backup_file = folder / "weather_backup.json"

try:
    original_rows = len(pd.read_csv(original_file))
    regex_rows = len(pd.read_csv(regex_file))
    cleaned_rows = len(pd.read_csv(cleaned_file))

    regex_rejected = original_rows - regex_rows
    pandas_removed = regex_rows - cleaned_rows

    col1, col2, col3 = st.columns(3)
    col1.metric("Original Records", original_rows)
    col2.metric("Regex Rejected", regex_rejected)
    col3.metric("Pandas Removed", pandas_removed)

    col4, col5 = st.columns(2)
    col4.metric("Final Cleaned Records", cleaned_rows)

    if backup_file.exists():
        col5.metric("Weather Backup", "Available")
    else:
        col5.metric("Weather Backup", "Not Available")

except (FileNotFoundError, pd.errors.EmptyDataError):
    st.warning("Some data health files are missing or empty.")

# CROP WATER CONSUMPTION

st.divider()
st.header("🌱 Crop-wise Water Consumption")

if not crop_data.empty:
    st.bar_chart(
        crop_data.set_index("crop")["total_water"]
    )
else:
    st.info("Crop analysis data is not available.")

# DAILY WATER USAGE

st.divider()
st.header("📈 Daily Water Usage")

if not daily_data.empty:
    st.line_chart(daily_data)
else:
    st.info("Daily water usage data is not available.")

# IRRIGATION COST COMPARISON

st.divider()
st.header("💰 Irrigation Cost Comparison")

if not cost_data.empty:
    st.dataframe(cost_data, use_container_width=True)

    numeric_columns = cost_data.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_columns:
        st.bar_chart(cost_data[numeric_columns])
else:
    st.info("Run cost_calculator.py first to generate the cost report.")

# WATER DEFICIT REPORT

st.divider()
st.header("💧 Crop Water Deficit Report")

if not deficit_data.empty:
    st.dataframe(deficit_data, use_container_width=True)
else:
    st.info("Run water_calculator.py first to generate the water deficit report.")

# WEATHER INFORMATION

st.divider()
st.header("🌤️ Weather Information")

try:
    with open(backup_file, "r") as file:
        weather = json.load(file)

    st.json(weather)

except (FileNotFoundError, json.JSONDecodeError):
    st.warning("Weather backup is not available.")

# RAIN FORECAST AND SMART WATERING ADVISOR

st.divider()
st.header("🌧️ 3-Day Rain Forecast & Smart Watering Advisor")

st.caption(
    "Forecast location currently uses the sample coordinates "
    "29.3956, 71.6836. Update these for your actual farm location."
)

if st.button("Get Latest Rain Forecast"):
    latitude = 29.3956
    longitude = 71.6836

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": [
            "precipitation_sum",
            "precipitation_probability_max"
        ],
        "forecast_days": 3,
        "timezone": "auto"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )
        response.raise_for_status()

        rain_data = response.json()
        daily = rain_data["daily"]

        rain_df = pd.DataFrame({
            "Date": daily["time"],
            "Rainfall (mm)": daily["precipitation_sum"],
            "Rain Probability (%)":
                daily["precipitation_probability_max"]
        })

        st.dataframe(rain_df, use_container_width=True)

        st.subheader("Rainfall Forecast")
        st.bar_chart(
            rain_df.set_index("Date")["Rainfall (mm)"]
        )

        st.subheader("Smart Watering Advice")

        for _, row in rain_df.iterrows():
            if (
                row["Rain Probability (%)"] >= 60
                and row["Rainfall (mm)"] >= 2
            ):
                st.warning(
                    f'{row["Date"]}: Rain is expected. '
                    "Consider delaying irrigation and checking soil moisture."
                )
            else:
                st.info(
                    f'{row["Date"]}: Check soil moisture before irrigation.'
                )

    except (requests.RequestException, KeyError, ValueError) as error:
        st.error(f"Unable to fetch rain forecast: {error}")

# WHAT-IF COST CALCULATOR

st.divider()
st.header("🧮 What-If Irrigation Cost Calculator")

st.write(
    "Adjust the values below to compare diesel, solar and canal irrigation costs."
)

col1, col2 = st.columns(2)

with col1:
    water_needed = st.slider(
        "Required Water (Liters)",
        1000, 100000, 10000, 1000
    )

    diesel_price = st.slider(
        "Diesel Price (Rs/Liter)",
        100, 500, 280, 10
    )

    diesel_consumption = st.slider(
        "Diesel Consumption (Liter/Hour)",
        0.5, 5.0, 1.5, 0.1
    )

with col2:
    pump_flow = st.slider(
        "Pump Output (Liters/Hour)",
        100, 10000, 2000, 100
    )

    irrigation_days = st.slider(
        "Irrigation Days",
        1, 120, 30
    )

    solar_maintenance = st.slider(
        "Solar Maintenance Cost (Rs/Day)",
        0, 5000, 50, 50
    )

    canal_cost = st.slider(
        "Canal Water Cost (Rs/Day)",
        0, 2000, 200, 10
    )

pumping_hours = water_needed / pump_flow

diesel_cost = (
    pumping_hours
    * diesel_consumption
    * diesel_price
    * irrigation_days
)

solar_cost = solar_maintenance * irrigation_days
canal_total_cost = canal_cost * irrigation_days

col1, col2, col3 = st.columns(3)

col1.metric(
    "Diesel Cost",
    f"Rs. {diesel_cost:,.2f}"
)

col2.metric(
    "Solar Cost",
    f"Rs. {solar_cost:,.2f}"
)

col3.metric(
    "Canal Cost",
    f"Rs. {canal_total_cost:,.2f}"
)

st.subheader("Cost Comparison")

comparison_df = pd.DataFrame({
    "Irrigation Method": ["Diesel", "Solar", "Canal"],
    "Total Cost (Rs)": [
        diesel_cost,
        solar_cost,
        canal_total_cost
    ]
})

st.bar_chart(
    comparison_df.set_index("Irrigation Method")
)

st.subheader("Cost Saving")

if solar_cost < diesel_cost:
    savings = diesel_cost - solar_cost
    st.success(
        f"Solar irrigation saves Rs. {savings:,.2f} "
        "compared with diesel."
    )
else:
    st.info(
        "With the selected values, solar irrigation "
        "does not show a saving compared with diesel."
    )

st.caption(
    "Note: This is a simplified operating-cost comparison. "
    "Solar installation cost and equipment depreciation are not included."
)

# CSV UPLOAD AND SUMMARY DOWNLOAD

st.divider()
st.header("📂 Upload Your Own Farm CSV")

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        uploaded_data = pd.read_csv(uploaded_file)

        st.subheader("Uploaded CSV Preview")
        st.dataframe(
            uploaded_data.head(10),
            use_container_width=True
        )

        st.subheader("CSV Data Summary")

        st.write("Total Rows:", len(uploaded_data))
        st.write("Total Columns:", len(uploaded_data.columns))
        st.write(
            "Missing Values:",
            int(uploaded_data.isnull().sum().sum())
        )

        st.write("Column Information")
        st.dataframe(
            uploaded_data.describe(include="all").transpose(),
            use_container_width=True
        )

        summary_csv = uploaded_data.describe(
            include="all"
        ).transpose().to_csv()

        st.download_button(
            label="⬇️ Download CSV Summary",
            data=summary_csv,
            file_name="farm_data_summary.csv",
            mime="text/csv"
        )

    except (pd.errors.ParserError, UnicodeDecodeError, ValueError) as error:
        st.error(f"Unable to read uploaded CSV: {error}")

    except Exception as error:
        st.error(f"An unexpected error occurred: {error}")

# FOOTER

st.divider()
st.caption(
    "Smart Crop Watering Planner | Python | Streamlit | "
    "Pandas | NumPy | Matplotlib | Open-Meteo API"
)
