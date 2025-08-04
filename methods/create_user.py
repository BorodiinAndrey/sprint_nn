import requests

from data.endpoints import BASE_URL, CREATE_USER_URL


class CreateUser:

    @staticmethod
    def post_create_user(payload=None):
        response = requests.post(f"{BASE_URL}{CREATE_USER_URL}", json=payload)
        json_response = response.json()
        token = json_response.get("access_token")

        return response.status_code, json_response, token
