
import pandas as pd

def clean_data(data):

    print("Original Records:", len(data))

    data = data.copy()

    data["timestamp"] = pd.to_datetime(data["timestamp"])

    missing_before = data.isnull().sum().sum()
    print("\nMissing Values Before Cleaning:", missing_before)

    data["soil_moisture"] = data["soil_moisture"].fillna(
        data["soil_moisture"].median()
    )

    data["runtime_hours"] = data["runtime_hours"].fillna(
        data["runtime_hours"].median()
    )

    data = data.drop_duplicates(subset=["timestamp"])

    data = data[
        (data["soil_moisture"] >= 0) &
        (data["soil_moisture"] <= 100)
    ]

    data = data[
        (data["water_liters"] >= 0) &
        (data["water_liters"] <= 5000)
    ]

    print("\nMissing Values After Cleaning:", data.isnull().sum().sum())
    print("Records After Cleaning:", len(data))
    print("Records Removed:", 329 - len(data))

    return data


if __name__ == "__main__":

    data = pd.read_csv("regex_validated_data.csv")

    cleaned_data = clean_data(data)

    cleaned_data.to_csv("cleaned_farm_data.csv", index=False)

    print("\nData Cleaning Completed!")
    print("Cleaned file saved successfully!")
