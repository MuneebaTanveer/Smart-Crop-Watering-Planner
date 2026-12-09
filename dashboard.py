
import streamlit as st
import pandas as pd
import requests
import json
import base64
from pathlib import Path

st.set_page_config(
    page_title="Smart Crop Watering Planner",
    page_icon="🌱",
    layout="wide"
)

BASE = Path(__file__).parent
HERO = BASE / "farm_hero.png"


def read_csv(filename):
    path = BASE / filename
    try:
        return pd.read_csv(path) if path.exists() else pd.DataFrame()
    except Exception:
        return pd.DataFrame()


def read_json(filename):
    path = BASE / filename
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    except Exception:
        return {}


farm = read_csv("cleaned_farm_data.csv")
original = read_csv("farm_data.csv")
regex = read_csv("regex_validated_data.csv")
crops = read_csv("crop_analysis.csv")
daily = read_csv("daily_water_usage.csv")
costs = read_csv("irrigation_cost_comparison.csv")
deficits = read_csv("water_deficit_report.csv")
weather_backup = read_json("weather_backup.json")


def find_column(df, options):
    for name in options:
        if name in df.columns:
            return name
    return None


def get_value(data, keys):
    if isinstance(data, dict):
        for key in keys:
            if key in data and data[key] is not None:
                return data[key]
        for value in data.values():
            result = get_value(value, keys)
            if result != "Not available":
                return result
    elif isinstance(data, list):
        for item in data:
            result = get_value(item, keys)
            if result != "Not available":
                return result
    return "Not available"


hero64 = (
    base64.b64encode(HERO.read_bytes()).decode()
    if HERO.exists() else ""
)

if hero64:
    hero_background = (
        'background-image:linear-gradient('
        '90deg,rgba(0,40,22,.88),'
        'rgba(0,65,35,.48),rgba(0,40,20,.12)),'
        f'url("data:image/png;base64,{hero64}");'
    )
else:
    hero_background = "background:linear-gradient(120deg,#004326,#16a05a);"


st.markdown(f"""
<style>
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {{
    background: #edf7ef !important;
}}

[data-testid="stSidebar"] {{
    background: linear-gradient(180deg,#003b25,#00633b) !important;
}}

[data-testid="stSidebar"] * {{
    color: white !important;
}}

.block-container {{
    max-width: 1650px;
    padding-top: 1.2rem;
}}

.hero {{
    {hero_background}
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    min-height: 245px;
    border-radius: 20px;
    padding: 28px 32px;
    color: white;
    margin-bottom: 20px;
    box-shadow: 0 8px 24px rgba(0,55,30,.18);
}}

.hero h1 {{
    color: white;
    font-size: 45px;
    font-weight: 850;
    margin: 0;
}}

.hero h2 {{
    color: #baff65;
    font-size: 30px;
    margin: 0 0 12px;
}}

.hero p {{
    color: white;
    font-size: 16px;
}}

.kpi {{
    background: white;
    border: 1px solid #ccebd7;
    border-left: 6px solid #24b86b;
    border-radius: 17px;
    padding: 18px 20px;
    min-height: 120px;
    box-shadow: 0 5px 16px rgba(0,70,35,.08);
}}

.kpi-label {{
    color: #456b55;
    font-size: 14px;
}}

.kpi-value {{
    color: #06452b;
    font-size: 30px;
    font-weight: 850;
    margin-top: 8px;
}}

.card-title {{
    font-size: 20px;
    font-weight: 800;
    color: #06472c;
    margin-bottom: 12px;
}}

div[data-testid="stVerticalBlockBorderWrapper"] {{
    background: white;
    border: 1px solid #d0ead9;
    border-radius: 17px;
    box-shadow: 0 5px 16px rgba(0,70,35,.07);
}}

.stButton>button,
.stDownloadButton>button {{
    background: #078b4b;
    color: white;
    border: 0;
    border-radius: 9px;
    font-weight: 700;
}}

.stButton>button:hover,
.stDownloadButton>button:hover {{
    background: #005c34;
    color: white;
}}

h1, h2, h3 {{
    color: #06452b;
}}

footer {{
    visibility: hidden;
}}
</style>
""", unsafe_allow_html=True)


# SIDEBAR NAVIGATION

with st.sidebar:

    st.markdown("""
    <div style='text-align:center;padding:12px 0 20px'>
        <div style='font-size:48px'>🌱💧</div>
        <div style='font-size:22px;font-weight:850'>Smart Crop</div>
        <div style='font-weight:650;color:#caff87'>
            Watering Planner
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### NAVIGATION")

    selected_page = st.radio(
        "Select Page",
        [
            "Dashboard",
            "Crop Analysis",
            "Weather",
            "Irrigation",
            "Cost Calculator",
            "Data Health",
            "CSV Upload"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.caption("Smart Irrigation Management System")


# COMMON HEADER

st.markdown("""
<div class="hero">
    <div style="float:right;background:#078b4b;
    padding:9px 15px;border-radius:25px;font-weight:700">
        🟢 System Ready
    </div>
    <h1>Smart Crop 🌱</h1>
    <h2>Watering Planner</h2>
    <p><b>Smart Irrigation Management System</b></p>
    <p>Monitor farm water usage, weather conditions, crop needs,</p>
    <p>and irrigation costs for smarter farming.</p>
</div>
""", unsafe_allow_html=True)


# DASHBOARD PAGE

if selected_page == "Dashboard":

    st.subheader("📊 Farm Overview")

    water_col = find_column(
        farm,
        ["water_liters", "water_used", "water"]
    )

    runtime_col = find_column(
        farm,
        ["runtime_hours", "runtime", "pump_runtime"]
    )

    total_water = (
        farm[water_col].sum()
        if water_col else 0
    )

    total_runtime = (
        farm[runtime_col].sum()
        if runtime_col else 0
    )

    a, b, c = st.columns(3)

    cards = [
        (a, "📋 Total Records", f"{len(farm):,}"),
        (b, "💧 Total Water Used", f"{total_water:,.0f} L"),
        (c, "🚜 Pump Runtime", f"{total_runtime:,.2f} Hours")
    ]

    for col, label, value in cards:
        with col:
            st.markdown(f"""
            <div class="kpi">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns(2)

    with left:
        with st.container(border=True):

            st.markdown(
                "<div class='card-title'>🌿 Crop-wise Water Consumption</div>",
                unsafe_allow_html=True
            )

            crop_col = find_column(crops, ["crop", "Crop"])
            amount_col = find_column(
                crops,
                ["total_water", "water_liters",
                 "total_water_liters", "Total Water"]
            )

            if crop_col and amount_col:
                chart = crops[[crop_col, amount_col]].set_index(crop_col)
                st.bar_chart(chart, color="#159b55")
            elif not crops.empty:
                st.dataframe(crops, hide_index=True, width="stretch")
            else:
                st.info("Crop analysis data not found.")

    with right:
        with st.container(border=True):

            st.markdown(
                "<div class='card-title'>📈 Daily Water Usage</div>",
                unsafe_allow_html=True
            )

            date_col = find_column(
                daily, ["date", "Date", "timestamp"]
            )
            daily_col = find_column(
                daily,
                ["total_water", "water_liters",
                 "total_water_liters", "water_usage"]
            )

            if date_col and daily_col:
                chart = daily[[date_col, daily_col]].set_index(date_col)
                st.line_chart(chart, color="#159b55")
            elif not daily.empty:
                numeric = daily.select_dtypes(include="number")
                if not numeric.empty:
                    st.line_chart(numeric)
                else:
                    st.dataframe(daily, width="stretch")
            else:
                st.info("Daily usage data not found.")

    st.write("")

    with st.container(border=True):
        st.markdown(
            "<div class='card-title'>🌧 Rain Forecast & Advice</div>",
            unsafe_allow_html=True
        )

        if st.button("Get Latest Rain Forecast"):

            try:
                params = {
                    "latitude": 29.3956,
                    "longitude": 71.6836,
                    "daily": [
                        "precipitation_sum",
                        "precipitation_probability_max"
                    ],
                    "forecast_days": 3,
                    "timezone": "auto"
                }

                response = requests.get(
                    "https://api.open-meteo.com/v1/forecast",
                    params=params,
                    timeout=15
                )
                response.raise_for_status()

                data = response.json()["daily"]

                st.session_state["rain_forecast"] = pd.DataFrame({
                    "Date": data["time"],
                    "Rainfall (mm)": data["precipitation_sum"],
                    "Rain Probability (%)":
                        data["precipitation_probability_max"]
                })

            except Exception as error:
                st.error(f"Weather error: {error}")

        if "rain_forecast" in st.session_state:

            rain = st.session_state["rain_forecast"]

            st.dataframe(
                rain,
                hide_index=True,
                width="stretch"
            )

            for _, row in rain.iterrows():
                if (
                    row["Rain Probability (%)"] >= 60
                    and row["Rainfall (mm)"] >= 2
                ):
                    st.warning(
                        f"{row['Date']}: Rain expected. "
                        "Consider delaying irrigation."
                    )
                else:
                    st.info(
                        f"{row['Date']}: Check soil moisture before watering."
                    )


# CROP ANALYSIS PAGE

elif selected_page == "Crop Analysis":

    st.title("🌿 Crop Analysis")
    st.write("Crop-wise water consumption and farming data.")

    if not crops.empty:
        st.dataframe(crops, hide_index=True, width="stretch")

        crop_col = find_column(crops, ["crop", "Crop"])
        amount_col = find_column(
            crops,
            ["total_water", "water_liters",
             "total_water_liters", "Total Water"]
        )

        if crop_col and amount_col:
            chart = crops[[crop_col, amount_col]].set_index(crop_col)
            st.subheader("Crop Water Consumption Chart")
            st.bar_chart(chart, color="#159b55")

        st.download_button(
            "Download Crop Analysis",
            crops.to_csv(index=False),
            "crop_analysis.csv",
            "text/csv"
        )
    else:
        st.warning("crop_analysis.csv file not found.")


# WEATHER PAGE

elif selected_page == "Weather":

    st.title("🌤 Weather Forecast")

    if st.button("Fetch 3-Day Weather Forecast"):

        try:
            params = {
                "latitude": 29.3956,
                "longitude": 71.6836,
                "daily": [
                    "precipitation_sum",
                    "precipitation_probability_max"
                ],
                "forecast_days": 3,
                "timezone": "auto"
            }

            response = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params=params,
                timeout=15
            )
            response.raise_for_status()

            data = response.json()["daily"]

            st.session_state["rain_forecast"] = pd.DataFrame({
                "Date": data["time"],
                "Rainfall (mm)": data["precipitation_sum"],
                "Rain Probability (%)":
                    data["precipitation_probability_max"]
            })

        except Exception as error:
            st.error(f"Weather unavailable: {error}")

    if "rain_forecast" in st.session_state:

        rain = st.session_state["rain_forecast"]

        st.dataframe(
            rain,
            hide_index=True,
            width="stretch"
        )

        st.subheader("Watering Recommendations")

        for _, row in rain.iterrows():

            if (
                row["Rain Probability (%)"] >= 60
                and row["Rainfall (mm)"] >= 2
            ):
                st.warning(
                    f"{row['Date']}: Rain expected. "
                    "Consider delaying watering."
                )
            else:
                st.success(
                    f"{row['Date']}: Check soil moisture before watering."
                )

    st.subheader("Saved Weather Backup")

    if weather_backup:
        st.json(weather_backup, expanded=False)
    else:
        st.info("No saved weather backup found.")


# IRRIGATION PAGE

elif selected_page == "Irrigation":

    st.title("💧 Irrigation Management")
    st.write("Water deficit information for different crops.")

    if not deficits.empty:

        st.dataframe(
            deficits,
            hide_index=True,
            width="stretch"
        )

        st.download_button(
            "Download Water Deficit Report",
            deficits.to_csv(index=False),
            "water_deficit_report.csv",
            "text/csv"
        )

    else:
        st.warning(
            "Water deficit report not found. "
            "Run water_calculator.py first."
        )

    st.subheader("Farm Water Usage")

    if not farm.empty:
        st.dataframe(
            farm.head(20),
            hide_index=True,
            width="stretch"
        )


# COST CALCULATOR PAGE

elif selected_page == "Cost Calculator":

    st.title("💰 Irrigation Cost Calculator")

    st.write(
        "Compare estimated operating costs of diesel, solar and canal irrigation."
    )

    with st.container(border=True):

        st.subheader("What-If Calculator")

        col1, col2 = st.columns(2)

        with col1:

            litres = st.number_input(
                "Required Water (Liters)",
                min_value=1000,
                max_value=100000,
                value=10000,
                step=1000
            )

            diesel_price = st.number_input(
                "Diesel Price (Rs/L)",
                min_value=100,
                max_value=500,
                value=280
            )

            diesel_use = st.number_input(
                "Diesel Use (L/hour)",
                min_value=0.5,
                max_value=5.0,
                value=1.5
            )

            pump_flow = st.number_input(
                "Pump Output (L/hour)",
                min_value=100,
                max_value=10000,
                value=2000
            )

        with col2:

            days = st.number_input(
                "Irrigation Days",
                min_value=1,
                max_value=120,
                value=30
            )

            solar_day = st.number_input(
                "Solar Maintenance Cost (Rs/day)",
                min_value=0,
                max_value=5000,
                value=50
            )

            canal_day = st.number_input(
                "Canal Cost (Rs/day)",
                min_value=0,
                max_value=2000,
                value=200
            )

        hours = litres / pump_flow

        diesel_total = hours * diesel_use * diesel_price * days
        solar_total = solar_day * days
        canal_total = canal_day * days

        st.subheader("Estimated Cost Results")

        x, y, z = st.columns(3)

        x.metric("Diesel Cost", f"Rs {diesel_total:,.0f}")
        y.metric("Solar Cost", f"Rs {solar_total:,.0f}")
        z.metric("Canal Cost", f"Rs {canal_total:,.0f}")

        if solar_total < diesel_total:
            st.success(
                f"Estimated solar operating-cost saving: "
                f"Rs {diesel_total - solar_total:,.0f}"
            )

        st.caption(
            "Simplified operating-cost estimate. "
            "Solar installation cost is not included."
        )

    st.divider()

    st.subheader("📊 Cost Comparison Chart")

    chart_data = pd.DataFrame({
        "Irrigation Method": ["Diesel", "Solar", "Canal"],
        "Estimated Cost (Rs)": [
            diesel_total,
            solar_total,
            canal_total
        ]
    })

    st.bar_chart(
        chart_data,
        x="Irrigation Method",
        y="Estimated Cost (Rs)",
        color="#2E8B57"
    )

    st.subheader("Saved Cost Comparison")

    if not costs.empty:

        st.dataframe(
            costs,
            hide_index=True,
            width="stretch"
        )

        st.download_button(
            "Download Cost Report",
            costs.to_csv(index=False),
            "irrigation_cost_comparison.csv",
            "text/csv"
        )

    else:
        st.info("No saved cost comparison file found.")



# DATA HEALTH PAGE

elif selected_page == "Data Health":

    st.title("🛡 Data Health & Cleaning Report")

    regex_rejected = max(len(original) - len(regex), 0)
    pandas_removed = max(len(regex) - len(farm), 0)

    a, b, c, d = st.columns(4)

    a.metric("Original Records", len(original))
    b.metric("Regex Rejected", regex_rejected)
    c.metric("Pandas Removed", pandas_removed)
    d.metric("Final Cleaned", len(farm))

    st.subheader("Data Source Status")

    backup_exists = (BASE / "weather_backup.json").exists()

    if backup_exists:
        st.success("Weather backup file is available.")
    else:
        st.warning("Weather backup file is not available.")

    st.subheader("Cleaned Farm Data")

    if not farm.empty:
        st.dataframe(
            farm,
            hide_index=True,
            width="stretch"
        )

        st.download_button(
            "Download Cleaned Data",
            farm.to_csv(index=False),
            "cleaned_farm_data.csv",
            "text/csv"
        )
    else:
        st.warning("Cleaned farm data file not found.")


# CSV UPLOAD PAGE

elif selected_page == "CSV Upload":

    st.title("📂 CSV Upload & Summary")

    st.write(
        "Upload a farm CSV file to preview records and download its summary."
    )

    uploaded_file = st.file_uploader(
        "Choose CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            uploaded_data = pd.read_csv(uploaded_file)

            st.success("CSV file uploaded successfully!")

            st.subheader("Uploaded Data Preview")

            st.dataframe(
                uploaded_data.head(20),
                hide_index=True,
                width="stretch"
            )

            a, b, c = st.columns(3)

            a.metric("Total Rows", len(uploaded_data))
            b.metric("Total Columns", len(uploaded_data.columns))
            c.metric(
                "Missing Values",
                int(uploaded_data.isna().sum().sum())
            )

            st.subheader("Statistical Summary")

            summary = uploaded_data.describe(
                include="all"
            ).transpose()

            st.dataframe(
                summary,
                width="stretch"
            )

            st.download_button(
                "Download CSV Summary",
                summary.to_csv(),
                "farm_data_summary.csv",
                "text/csv"
            )

        except Exception as error:
            st.error(f"Could not read CSV file: {error}")

    else:
        st.info("Please upload a CSV file to continue.")


# FOOTER

st.markdown("""
<hr>
<div style='text-align:center;color:#286447;
padding:15px;font-weight:650'>
🌱 Smart Crop Watering Planner
<br>
Python · Streamlit · Pandas · Open-Meteo
</div>
""", unsafe_allow_html=True)
