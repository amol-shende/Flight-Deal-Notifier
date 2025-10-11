from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

account_sid = os.getenv('ACCOUNT_SID')
auth_token = os.getenv('AUTH_TOKEN')

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def send_message(self, message):
        client = Client(account_sid, auth_token)
        response = client.messages.create(
            body = message,
            from_ = "+12317427330",
            to = "+918080369961"
        )
        print(response.status)
