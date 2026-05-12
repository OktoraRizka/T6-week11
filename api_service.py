import requests

class ApiService:
    BASE_URL = "https://api.pahrul.my.id/api/posts"
    TIMEOUT = 10

    def get_posts(self):
        response = requests.get(self.BASE_URL, timeout=self.TIMEOUT)
        response.raise_for_status()
        return response.json()['data']

    def create_post(self, data):
        return requests.post(self.BASE_URL, json=data, timeout=self.TIMEOUT)

    def update_post(self, post_id, data):
        response = requests.put(f"{self.BASE_URL}/{post_id}", json=data, timeout=self.TIMEOUT)
        response.raise_for_status()
        return response.json()

    def delete_post(self, post_id):
        response = requests.delete(f"{self.BASE_URL}/{post_id}", timeout=self.TIMEOUT)
        response.raise_for_status()
        return True