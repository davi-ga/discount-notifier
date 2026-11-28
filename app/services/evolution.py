from app.utils import secrets
import requests


class EvolutionAPIService:

    def __init__(self):
        self.headers = {
            "apikey": secrets.EVOLUTION_API_KEY,
            "Content-Type": "application/json",
        }
        self.url = secrets.EVOLUTION_URL
        self.warning_group = secrets.EVOLUTION_WARNING_GROUP
        self.instance_name = secrets.EVOLUTION_INSTANCE_NAME

    def _build_payload(self, message):
        return {
            "number": f"{self.warning_group}@g.us",
            "textMessage": {"text": message},
            "delay": 123,
        }

    def send_message_to_group(self, message):

        url = f"{self.url.rstrip('/')}/message/sendText/{self.instance_name}"
        payload = self._build_payload(message=message)

        requests.post(url, json=payload, headers=self.headers)
