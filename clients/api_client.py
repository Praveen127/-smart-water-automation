import requests
from utils.config import Config

class APIClient:
    def __init__(self):
        self.base_url = Config.BASE_URL
        self.headers = {
            "Authorization": f"Bearer {Config.API_TOKEN}",
            "Content-Type": "application/json"
        }

    def get_device_data(self, device_id):
        return requests.get(f"{self.base_url}/devices/{device_id}", headers=self.headers)

    def get_alerts(self, device_id):
        return requests.get(f"{self.base_url}/alerts/{device_id}", headers=self.headers)
