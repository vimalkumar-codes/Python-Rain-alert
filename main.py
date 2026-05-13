import requests
from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

account_sid = os.getenv("ACCOUNT_SID")
auth_token = os.getenv("AUTH_TOKEN")

OWM_Endpoint = os.getenv("OWM_Endpoint")
api_key = os.getenv("API_KEY")

weather_params = {
    "lat": 44.34,
    "lon": 10.99,
    "appid": api_key,
    "cnt": 4
}

response =  requests.get(OWM_Endpoint, params=weather_params)
response.raise_for_status()
weather_data = response.json()
# print(weather_data["list"][0]["weather"][0]["id"])

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        messaging_service_sid='MG05e326e91f687699b982a51c7a484ce2',
        body="It's going to rain today. Remember to bring an umbrella!",
        to='+919696295697'
    )
    print(message.status)