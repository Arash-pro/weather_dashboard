import os
import pandas as pd

DATA_FILE = os.path.join("data", "weather.csv")

def forecast_to_dataframe(forecast_json):
    hourly = forecast_json.get("hourly", {})
    df = pd.DataFrame(hourly)
    
    if "time" in df.columns:
        df["time"] = pd.to_datetime(df["time"])
    return df

def save_dataframe(df, path=DATA_FILE):
    folder = os.path.dirname(path)
    if folder and not os.path.exists(folder):
        os.makedirs(folder)
    df.to_csv(path, index=False, encoding="UTF-8")
    return path

def summarize(df):
    if df.empty or "temperature_2m" not in df.columns:
        return {"min_temp" : 0, "max_temp" : 0, "mean_temp" : 0}
    return {
        "min_temp" : float(df["temperature_2m"].min()),
        "max_temp" : float(df["temperature_2m"].max()),
        "mean_temp" : float(df["temperature_2m"].mean())
    }

def filter_by_hours(df, start_hour, end_hour):
    df = df[(df["time"].dt.hour >= start_hour) & (df["time"].dt.hour <= end_hour)]
    return df


