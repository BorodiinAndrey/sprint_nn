import requests
from data.endpoints import BASE_URL, PATCH_ANNOUNCEMENT


class PatchAnnouncement:

    @staticmethod
    def patch_announcement(token=None, data=None, announcement_id=None):
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.patch(f"{BASE_URL}{PATCH_ANNOUNCEMENT}{announcement_id}", headers=headers, json=data)
        return response.status_code, response.json()
