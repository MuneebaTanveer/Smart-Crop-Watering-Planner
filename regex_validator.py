
import pandas as pd
import re

def validate_data(data):

    valid_zone = data["zone_id"].astype(str).str.match(r"^Z\d{2}$")

    valid_timestamp = data["timestamp"].astype(str).apply(
        lambda x: bool(re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", x))
    )

    valid_dates = pd.to_datetime(
        data["timestamp"], format="%Y-%m-%d %H:%M", errors="coerce"
    ).notna()

    valid_records = valid_zone & valid_timestamp & valid_dates

    print("Total Records:", len(data))
    print("Valid Records:", valid_records.sum())
    print("Invalid Records:", (~valid_records).sum())

    invalid_data = data[~valid_records]

    print("\nInvalid Records:")
    print(invalid_data)

    return data[valid_records].copy()


if __name__ == "__main__":
    data = pd.read_csv("farm_data.csv")
    cleaned_data = validate_data(data)
    cleaned_data.to_csv("regex_validated_data.csv", index=False)

    print("\nRegex validation completed!")
    print("Validated data saved successfully!")
