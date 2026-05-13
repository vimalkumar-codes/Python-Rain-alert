import requests

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/weather"
api_key = ""

weather_params = {
    "lat": 27.8833,
    "lon": 79.9167,
    "appid": api_key
}

response =  requests.get(OWM_Endpoint, params=weather_params)
data = response.json()
print(data)
print(data["cod"])
