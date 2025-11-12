import json

from ...http.requests import request

class DiscordMessenger:
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send_message(self, text: str):
        headers = {'Content-type': 'application/json'}
        message = {'content': text}

        response = request(method='POST', url=self.webhook_url, headers=headers, data=json.dumps(message))
        return response.text
