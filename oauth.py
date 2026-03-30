import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=-25.43&longitude=-49.27&current_weather=true"

res = requests.get(url)
data = res.json()

print("Temperatura:", data["current_weather"]["temperature"])
print("Vento:", data["current_weather"]["windspeed"])