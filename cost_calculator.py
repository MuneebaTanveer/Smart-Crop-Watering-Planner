
import pandas as pd
from pathlib import Path

def calculate_costs():

    print("IRRIGATION COST COMPARISON")
    print("-------------------------------")

    water_needed = float(input("Enter required water in liters: "))
    diesel_price = float(input("Enter diesel price per liter (Rs): "))
    diesel_consumption = float(input("Enter diesel used per hour (liters): "))
    pump_flow = float(input("Enter pump water output per hour (liters): "))
    solar_cost = float(input("Enter solar maintenance cost per day (Rs): "))
    canal_cost = float(input("Enter canal irrigation cost per day (Rs): "))
    season_days = int(input("Enter number of irrigation days: "))

    if (
        water_needed <= 0 or
        diesel_price < 0 or
        diesel_consumption <= 0 or
        pump_flow <= 0 or
        solar_cost < 0 or
        canal_cost < 0 or
        season_days <= 0
    ):
        print("Invalid input! Please enter valid positive values.")
        return

    pumping_hours = water_needed / pump_flow

    diesel_used = pumping_hours * diesel_consumption

    diesel_daily_cost = diesel_used * diesel_price

    solar_daily_cost = solar_cost

    canal_daily_cost = canal_cost

    diesel_season_cost = diesel_daily_cost * season_days
    solar_season_cost = solar_daily_cost * season_days
    canal_season_cost = canal_daily_cost * season_days

    print("\nCOST COMPARISON")
    print("-------------------------------")

    print("Pumping Hours:", round(pumping_hours, 2))
    print("Diesel Seasonal Cost: Rs.", round(diesel_season_cost, 2))
    print("Solar Seasonal Cost: Rs.", round(solar_season_cost, 2))
    print("Canal Seasonal Cost: Rs.", round(canal_season_cost, 2))

    savings = diesel_season_cost - solar_season_cost

    print("\nSolar Savings Compared to Diesel: Rs.", round(savings, 2))

    results = pd.DataFrame({
        "Irrigation Method": ["Diesel", "Solar", "Canal"],
        "Seasonal Cost (Rs)": [
            diesel_season_cost,
            solar_season_cost,
            canal_season_cost
        ]
    })

    output_file = Path(__file__).parent / "irrigation_cost_comparison.csv"
    results.to_csv(output_file, index=False)

    print("\nCost comparison saved successfully!")


if __name__ == "__main__":
    calculate_costs()
