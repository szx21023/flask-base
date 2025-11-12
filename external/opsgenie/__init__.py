import json

from .const import ALERT_URL
from ...http.requests import request

class OpsgenieMessenger:
    def __init__(self, api_token: str):
        self.api_token = api_token
    
    def send_alert(self, data: dict):
        """
        The parameter `data` should contain the following
        keys:
        - message: The message to be sent
        - description: The description of the alert
        - priority: The priority of the alert (P1, P2, P3, P4)
        - responders: A list of responders to be notified
        - type: The type of responder (user or team)

        example:
        {
            "message": "🔔 API-triggered alert",
            "description": "Testing forwarding rule to a specific team",
            "priority": "P2",
            "responders": [
                {
                    "type": "team",
                    "name": "DevOps"
                }
            ]
        }
        """
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'GenieKey {self.api_token}'
        }
        response = request(method='POST', url=ALERT_URL, headers=headers, data=json.dumps(data))
        return response.text