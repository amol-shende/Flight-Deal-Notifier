#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import FlightData

# Fetching destination data from our sheet
dm_obj = DataManager()
destination_data = dm_obj.get_sheet_data()
# print(destination_data)
flight_search = FlightSearch()
flight_data = FlightData()

# for row in destination_data:
#     print(row["iataCode"])
#     deals_data = flight_search.get_deals(row["iataCode"])
#
row = destination_data[0]
print(row)
deals_data = flight_search.get_deals(row['iataCode'])
print("deals data returned")
print(deals_data)
# deals_list = deals_data["data"]
# if len(deals_list) > 0:
#     flight_data.search_deals(deals_list,row)
# else:
#     print("No deals found")
#     raise Exception("No deals found")
