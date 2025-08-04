import requests

from data.endpoints import BASE_URL, CREATE_USER_URL


class CreateUser:

    @staticmethod
    def post_create_user(payload=None):
        response = requests.post(f"{BASE_URL}{CREATE_USER_URL}", json=payload)

        return response.status_code, response.json()
