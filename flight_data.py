from notification_manager import NotificationManager
from datetime import datetime

class FlightData:
    #This class is responsible for structuring the flight data.

    def search_deals(self, deal_list, row):
        notification_obj = NotificationManager()
        for deal in deal_list:
            deal_grand_total = float(deal["price"]["grandTotal"])
            historical_low_deal = row["lowestPrice"]
            if deal_grand_total < historical_low_deal:
                destination_city = row["city"]
                departure_datetime = deal["itineraries"][0]["segments"][0]["departure"]["at"]
                departure_date = datetime.strptime(departure_datetime, "%Y-%m-%dT%H:%M:%S").strftime("%d-%m-%Y")
                departure_time = departure_datetime.split("T")[1]
                message = f"Alert for a great flight deal from London to {destination_city} on {departure_date} at {departure_time} at just GBP{deal_grand_total}."
                print(f"{destination_city} : {deal_grand_total}")
                notification_obj.send_message(message)
