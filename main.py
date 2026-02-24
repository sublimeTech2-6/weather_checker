import requests

city = input("Enter City name: ")

api_key = "adaeece7faaf9615a65b6bf39c214606"
units = "m"

url = f"http://api.weatherstack.com/current?access_key={api_key}&query={city}&units={units}"

def run():
    print("Weather Checker")
    response = requests.get(url)
    if response.status_code!=200:
        print("error connecting to wheather service")
        return



    data=response.json()
    print(data)

    weather={
        "city_name":data["location"]["name"],
        "country"   :data["location"]["country"],
        "local_time":data["location"]["localtime"],
        "Temperature":data["current"]["temperature"],
        "Weather_condition":data["current"]["weather_descriptions"],
        # "weather_pressure":["current"]["pressure"],
        "wind_speed":data["current"]["wind_speed"],
        "humidity":data["current"]["humidity"]


    }
    print("Current Weather:")
    for key, value in weather.items():
        print(f"{key}: {value}")
run()
