from datetime import datetime,timedelta
from dotenv import load_dotenv
import os
import requests

load_dotenv()

client_id = "psjcalsp7vY9M1mmQAxy99ClYvAMU6Jc"
client_secret = "Ph6K9KeOs3wf7yaA"
token_url = "https://test.api.amadeus.com/v1/security/oauth2/token"
deal_url = "https://test.api.amadeus.com/v2/shopping/flight-offers"
origin_location = "LON"
stay_duration = 7
# TOKEN = os.getenv("TOKEN")
TOKEN = "To754tI988mhIpDQaFxClx4F94SV"

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.

    def get_token(self):
        header = {"Content-Type": "application/x-www-form-urlencoded"}
        body = {
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret
        }
        response = requests.post(url=token_url,data=body,headers=header)
        response.raise_for_status()
        print(response.json()["access_token"])
        global TOKEN
        TOKEN = response.json()["access_token"]

    def get_deals(self,destination_city_code):
        from_date = datetime.today().date() + timedelta(days=1)
        to_date = datetime.today().date() + timedelta(days=stay_duration+1)
        print(f"from_date: {from_date}, to_date: {to_date}")
        header = {"Authorization": "Bearer " +TOKEN}
        param = {
            "originLocationCode" : origin_location,
            "destinationLocationCode" : destination_city_code,
            "departureDate" : f"{from_date}",
            "adults" : "1",
            "nonStop" : "true",
            "currencyCode" : "GBP",
            "returnDate" : to_date
        }
        response_data = []
        try:
            response = requests.get(url=deal_url, params=param, headers=header)
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 401:
                print("Token expired...")
                self.get_token()
                response_data = self.get_deals(destination_city_code)
        else:
            response_data = response.json()
        return response_data
