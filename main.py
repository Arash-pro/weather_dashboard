import pandas as pd
from modules.weather_api import find_cities, get_forecast
from modules.data_processor import (
    forecast_to_dataframe, save_dataframe, summarize
)

def main():
    city = input("City: ")
    results = find_cities(city)
    if not results:
        print("No city found!")
        return

    print("\nI have found:")
    for i, r in enumerate(results, start=1):
        print(f"""
{i}. name = {r['name']}
     country = {r.get("country", "unkown")}
     state = {r.get("state", "unkown")}
     region = {r.get("region", "unkown")}
""")

    try:
        choice = int(input("Insert the number: "))
        selected = results[choice - 1]
    except (ValueError, IndexError):
        print("Invalid choice.")
        return

    forecast = get_forecast(selected["latitude"], selected["longitude"])

    df = forecast_to_dataframe(forecast)
    path = save_dataframe(df)
    summary = summarize(df)

    print(f"\nData saved to {path}")
    print(f"Min: {summary['min_temp']:.1f} ℃")
    print(f"Max: {summary['max_temp']:.1f} ℃")
    print(f"Mean: {summary['mean_temp']:.1f} ℃")
    
    

if __name__ == "__main__":
    main()
