import requests
from data.endpoints import BASE_URL, DELETE_ANNOUNCEMENT


class DeleteAnnouncement:

    @staticmethod
    def delete_announcement(token=None, announcement_id=None):
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{BASE_URL}{DELETE_ANNOUNCEMENT}{announcement_id}", headers=headers)
        return response.status_code, response.json()