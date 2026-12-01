
import csv
import random
from datetime import datetime, timedelta

data = []

start_date = datetime(2026, 8, 1)

crops = ["Wheat", "Rice", "Cotton"]

for i in range(330):
    date = start_date + timedelta(hours=i)

    row = {
        "timestamp": date.strftime("%Y-%m-%d %H:%M"),
        "zone_id": f"Z0{(i % 3) + 1}",
        "crop": crops[i % 3],
        "soil_moisture": random.randint(15, 60),
        "runtime_hours": round(random.uniform(0.5, 5), 2),
        "water_liters": random.randint(200, 1000)
    }

    data.append(row)

# Add some data problems for testing
data[10]["soil_moisture"] = ""
data[20]["timestamp"] = data[19]["timestamp"]
data[30]["zone_id"] = "INVALID-ID"
data[60]["runtime_hours"] = ""
data[90]["soil_moisture"] = 99
data[120]["water_liters"] = 50000

with open("farm_data.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

print("Farm dataset created successfully!")
print("Total records:", len(data))
