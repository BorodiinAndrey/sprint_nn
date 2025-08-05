import requests
from data.endpoints import BASE_URL, LOGIN_USER_URL, DELETE_ANNOUNCEMENT


class LoginUser:

    @staticmethod
    def post_login_user(payload=None, id=None):
        response = requests.post(f"{BASE_URL}{DELETE_ANNOUNCEMENT}{id}", json=payload)
        return response.status_code, response.json()