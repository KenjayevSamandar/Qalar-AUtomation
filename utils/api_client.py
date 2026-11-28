import requests
import os

class APIClient:
    def __init__(self):
        # Manzilni bitta joyda saqlaymiz
        self.base_url = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")

    def get(self, endpoint, **kwargs):
        return requests.get(f"{self.base_url}{endpoint}", **kwargs)

    def post(self, endpoint, **kwargs):
        return requests.post(f"{self.base_url}{endpoint}", **kwargs)

# Tizimda bitta umumiy obyekt yaratamiz
api_client = APIClient()
