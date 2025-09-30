from twilio.rest import Client

account_sid = "ACaad388bf98001de96d95653fe6f7ee40"
auth_token = "683561ef26edc885dc5b3827f8f49fdf"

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
