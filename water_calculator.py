
import pandas as pd
from pathlib import Path

def calculate_water_deficit():

    file_path = Path(__file__).parent / "cleaned_farm_data.csv"

    data = pd.read_csv(file_path)

    crop_water_requirement = {
        "Wheat": 5.0,
        "Rice": 8.0,
        "Cotton": 6.0
    }

    soil_moisture_target = {
        "Wheat": 40,
        "Rice": 50,
        "Cotton": 45
    }

    results = []

    for crop in crop_water_requirement:

        crop_data = data[data["crop"] == crop]

        average_moisture = crop_data["soil_moisture"].mean()

        daily_requirement = crop_water_requirement[crop]

        target_moisture = soil_moisture_target[crop]

        deficit = max(0, target_moisture - average_moisture)

        if deficit > 0:
            recommendation = "Irrigation Required"
        else:
            recommendation = "No Immediate Irrigation"

        results.append({
            "Crop": crop,
            "Average Soil Moisture": round(average_moisture, 2),
            "Target Soil Moisture": target_moisture,
            "Daily Water Requirement (mm)": daily_requirement,
            "Moisture Deficit (%)": round(deficit, 2),
            "Recommendation": recommendation
        })

    result_data = pd.DataFrame(results)

    print("CROP WATER DEFICIT ANALYSIS")
    print("--------------------------------")
    print(result_data.to_string(index=False))

    output_file = Path(__file__).parent / "water_deficit_report.csv"

    result_data.to_csv(output_file, index=False)

    print("\nWater deficit report saved successfully!")


if __name__ == "__main__":
    calculate_water_deficit()
