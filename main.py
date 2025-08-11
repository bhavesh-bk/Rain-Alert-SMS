import requests
import os
from twilio.rest import Client

account_sid = "ACdb0a9906f25a212e36c4cdf03f826686"
auth_token = os.environ.get("AUTH_TOKEN")

parameters = {
    "lat" : 12.9629,
    "lon" : 77.5775,
    "appid" : os.environ.get("OWM_API_KEY")
}

response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast", params=parameters)

response.raise_for_status()

will_rain = False
weather_data = response.json()
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]['id']
    if int(condition_code) < 700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="It's going to rain today. Be sure to bring an umbrella.",
        from_="+17348021771",
        to="+917899259624",
    )
    print(message.status)