import requests
from data.endpoints import BASE_URL, LOGIN_USER_URL


class LoginUser:

    @staticmethod
    def post_login_user(payload=None):
        response = requests.post(f"{BASE_URL}{LOGIN_USER_URL}", json=payload)
        return response.status_code, response.json()
