# 🌱 Smart Crop Watering Planner

### Smart Crop Watering and Tube-Well Cost Planner Using Python

## 📌 Project Overview

Smart Crop Watering Planner is a Python-based project designed to help farmers manage irrigation efficiently, monitor weather conditions, analyze crop water consumption, and compare irrigation costs.

The system uses weather information, farm data analysis, and irrigation cost calculations to support better water management decisions and reduce unnecessary water usage.

## 🎯 Project Objectives

- Monitor crop water consumption.
- Analyze soil moisture and irrigation requirements.
- Provide weather-based watering recommendations.
- Avoid unnecessary irrigation before expected rainfall.
- Calculate crop-wise water deficits.
- Compare Diesel, Solar, and Canal irrigation costs.
- Provide an interactive dashboard for data visualization.

## ✨ Main Features

1. **Weather Monitoring:** Fetches live weather information using Open-Meteo API.
2. **Offline Weather Backup:** Uses saved weather data when the API is unavailable.
3. **Crop Analysis:** Analyzes water consumption and crop data.
4. **Water Deficit Calculator:** Estimates crop-wise water requirements.
5. **Rain Advisor:** Provides watering recommendations based on rainfall forecasts.
6. **Cost Calculator:** Compares Diesel, Solar, and Canal irrigation costs.
7. **Data Cleaning:** Uses Regex and Pandas for data validation and cleaning.
8. **Interactive Dashboard:** Displays charts, summary cards, and analysis.
9. **CSV Upload:** Allows users to upload farm datasets and download summaries.
10. **What-If Calculator:** Allows users to change inputs and compare estimated costs.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Requests
- Open-Meteo API
- Git and GitHub

## 📂 Project Files

| File | Description |
|---|---|
| `dashboard.py` | Main Streamlit dashboard |
| `analysis_engine.py` | Farm data analysis |
| `data_loader.py` | Loads farm datasets |
| `data_cleaner.py` | Cleans farm data |
| `regex_validator.py` | Validates records using Regex |
| `water_calculator.py` | Calculates water deficits |
| `cost_calculator.py` | Calculates irrigation costs |
| `rain_advisor.py` | Provides rainfall-based advice |
| `weather_backup.py` | Saves weather information |
| `weather_fallback.py` | Handles offline weather backup |
| `visualize_data.py` | Generates data visualization charts |
| `farm_data.csv` | Sample farm dataset |
| `requirements.txt` | Required Python libraries |

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MuneebaTanveer/Smart-Crop-Watering-Planner.git
```

### 2. Open Project Folder

```bash
cd Smart-Crop-Watering-Planner
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Dashboard

```bash
python -m streamlit run dashboard.py
```

## 🌐 Live Dashboard

[Open Smart Crop Watering Planner](https://smart-crop-watering-planner-rkc5rl8q5hparcjm475jb9.streamlit.app)

## 💻 GitHub Repository

[View Source Code on GitHub](https://github.com/MuneebaTanveer/Smart-Crop-Watering-Planner)

## 📊 Project Outcome

The project provides an interactive platform for analyzing farm water usage, estimating irrigation requirements, monitoring weather conditions, and comparing irrigation operating costs.

It demonstrates how Python, data analysis, and visualization can support smarter irrigation planning.

## 👩‍💻 Project Information

**Project Name:** Smart Crop Watering Planner

**Programming Language:** Python

**Dashboard Framework:** Streamlit

**Repository:** MuneebaTanveer/Smart-Crop-Watering-Planner