
import pandas as pd
from pathlib import Path

def load_farm_data():
    file_path = Path(__file__).parent / "farm_data.csv"

    try:
        data = pd.read_csv(file_path)

        print("Farm data loaded successfully!")
        print("\nTotal Records:", len(data))
        print("\nDataset Columns:")
        print(data.columns.tolist())

        print("\nFirst 5 Records:")
        print(data.head())

        return data

    except FileNotFoundError:
        print("Error: farm_data.csv file not found!")

    except Exception as e:
        print("Error loading data:", e)


if __name__ == "__main__":
    load_farm_data()
