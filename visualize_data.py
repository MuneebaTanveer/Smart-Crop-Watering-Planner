
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).parent
charts_folder = folder / "charts"
charts_folder.mkdir(exist_ok=True)

crop_data = pd.read_csv(folder / "crop_analysis.csv", index_col=0)
daily_data = pd.read_csv(folder / "daily_water_usage.csv")
cost_data = pd.read_csv(folder / "irrigation_cost_comparison.csv")

plt.figure(figsize=(8, 5))
crop_data["total_water"].plot(kind="bar")
plt.title("Crop-wise Water Consumption")
plt.xlabel("Crop")
plt.ylabel("Water Consumption (Liters)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(charts_folder / "crop_water_consumption.png")
plt.close()

plt.figure(figsize=(10, 5))
plt.plot(
    daily_data["date"],
    daily_data["total_water_liters"],
    marker="o"
)
plt.title("Daily Water Usage")
plt.xlabel("Date")
plt.ylabel("Water Consumption (Liters)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(charts_folder / "daily_water_usage.png")
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(
    cost_data["Irrigation Method"],
    cost_data["Seasonal Cost (Rs)"]
)
plt.title("Irrigation Cost Comparison")
plt.xlabel("Irrigation Method")
plt.ylabel("Seasonal Cost (Rs)")
plt.tight_layout()
plt.savefig(charts_folder / "irrigation_cost_comparison.png")
plt.close()

print("All charts generated successfully!")
print("Charts saved in the charts folder.")
