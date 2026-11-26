import requests
# import json

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

def find_cities(city_name):
    params = {
        "name" : city_name,
        "count" : 10,
        "language" : "en",
        "format" : "json"

    }

    response = requests.get(GEO_URL, params=params)
    if response.status_code != 200:
        return []
    data = response.json()
    # with open("test.json", "w", encoding="UTF-8") as fhand:
    #     json.dump(data, fhand, indent=4)
    return data.get("results", [])

def get_forecast(lat, lon):
    params = {
        "latitude" : lat,
        "longitude" : lon,
        "current" : "temperature_2m,wind_speed_10m",
        "hourly" : "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto"
    }
    response = requests.get(FORECAST_URL, params=params)
    if response.status_code != 200:
        return {}
    return response.json()

# latitude = find_cities("Parand")[0].get("latitude")
# longitude = find_cities("Parand")[0].get("longitude")
# print(latitude, longitude)
# results = get_forecast(latitude, longitude)
# print(results)
# with open("results.json", "w", encoding="UTF-8") as fhand:
#     json.dump(results, fhand, indent=4)