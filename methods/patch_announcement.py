import requests
from data.endpoints import BASE_URL, PATCH_ANNOUNCEMENT


class PatchAnnouncement:

    @staticmethod
    def patch_announcement(token=None, data=None, announcement_id=None):
        headers = {"Authorization": f"Bearer {token}"}
        files = {key: (None, str(value)) for key, value in data.items()}
        response = requests.patch(f"{BASE_URL}{PATCH_ANNOUNCEMENT}{announcement_id}", headers=headers, files=files)
        return response.status_code, response.json()
