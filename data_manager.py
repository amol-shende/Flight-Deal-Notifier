import requests

URL_PRICES = "https://api.sheety.co/6f2f3ca05ac353bfcc451313ef8e1156/copyOfFlightDeals/prices"
headers = {"Authorization": "Bearer sdfh739732ybfwur47w98w3brl"}

class DataManager:
    #This class is responsible for talking to the Google Sheet.

    def get_sheet_data(self):
        response =requests.get(URL_PRICES,headers=headers)
        response.raise_for_status()
        return response.json()["prices"]
