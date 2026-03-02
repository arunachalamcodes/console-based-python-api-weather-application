import requests
city=input("enter the city name: ")

position=requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}")
value=position.json()

lat=value["results"][0]["latitude"]
lon=value["results"][0]["longitude"]

weather_val=requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true")

current=weather_val.json()
print(f'{current["current_weather"]["temperature"]}C')






