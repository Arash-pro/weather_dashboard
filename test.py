import requests
import csv, os, json


city_name = input("City: ")
get_geo_url = "https://geocoding-api.open-meteo.com/v1/search?name=" + city_name + "&count=10&language=en&format=json"

response = requests.get(get_geo_url)
data = response.json()
geo_lat_long = {}
i = 0
print("I have found:")
for result in data["results"]:
    i += 1
    print(f"""
{i}.name = {result["name"]}
country = {result["country"]}
state = {result.get("admin1", "Unknown")}
region = {result.get("admin2", "Unkown")}
city = {result.get("admin3", "Unkown")}
town = {result.get("admin4", "Unkown")}
""")

choice = int(input("Insert the number: "))
choosen_dict = data["results"][choice - 1]
lat = choosen_dict["latitude"] 
long = choosen_dict["longitude"]
print(lat,long)



bas_url = "https://api.open-meteo.com/v1/forecast?latitude=" + str(lat) + "&longitude="+ str(long) +"&current=temperature_2m,wind_speed_10m&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"
response = requests.get(bas_url)
with open("test_file.json", "w" ,encoding="utf-8") as fhand:
    test_json_data = json.dump(response.json(), fhand, indent=4)

print(f"""Next 5 hours weather forcast for:
name = {choosen_dict["name"]}
country = {choosen_dict["country"]}
state = {choosen_dict.get("admin1", "Unknown")}
region = {choosen_dict.get("admin2", "Unkown")}
city = {choosen_dict.get("admin3", "Unkown")}
town = {choosen_dict.get("admin4", "Unkown")}
""")

with open("test_file.json", "r", encoding="utf-8") as fhand:
    choosen_city_forcat_data =  json.load(fhand)

current_time = choosen_city_forcat_data["current"]["time"][:14] + "00"
current_time_hour_index = choosen_city_forcat_data["hourly"]["time"].index(current_time)
print(current_time_hour_index)


for i in range(current_time_hour_index, current_time_hour_index+5):
    print("time:", choosen_city_forcat_data["hourly"]["time"][i])
    print("Tempratuare:", choosen_city_forcat_data["hourly"]["temperature_2m"][i])
    print("Wind Speed:" ,choosen_city_forcat_data["hourly"]["relative_humidity_2m"][i])