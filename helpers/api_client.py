import requests
from urls import BASE_URL

class ApiClient:
    def __init__(self, access_token=None):
        self.base_url = f"{BASE_URL}/api"
        self.access_token = access_token
    
    def create_order(self, ingredients):
        url = f"{self.base_url}/orders"
        headers = {"Authorization": self.access_token} if self.access_token else {}
        return requests.post(url, json={"ingredients": ingredients}, headers=headers)
    
    def get_user_orders(self):
        if self.access_token:
            url = f"{self.base_url}/orders"
            headers = {"Authorization": self.access_token}
            return requests.get(url, headers=headers)
        return None