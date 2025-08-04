import requests

from data.endpoints import BASE_URL, CREATE_ANNOUNCEMENT


class CreateAnnouncement:

    @staticmethod
    def post_create_announcement(token=None, data=None):
        headers = {"Authorization": f"Bearer {token}"}
        files = {key: (None, str(value)) for key, value in data.items()}

        response = requests.post(f"{BASE_URL}{CREATE_ANNOUNCEMENT}", headers=headers, files=files)
        return response.status_code, response.json()
