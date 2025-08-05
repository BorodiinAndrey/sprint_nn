import allure
from data.create_announcement_data import announcement_data
from data.patch_announcement_data import announcement_patch_data
from methods.create_announcement import CreateAnnouncement
from methods.create_user import CreateUser
from methods.login_user import LoginUser
from methods.patch_announcement import PatchAnnouncement


@allure.feature("Тесты на редактирование объявления")
class TestPatchAnnouncement:

    @allure.title("Проверка успешного редактирования любого поля объявления")
    def test_patch_announcement(self, user_payload):
        status_code, response_body = CreateUser.post_create_user(payload=user_payload)

        payload = {
            "email": response_body["user"]["email"],
            "password": user_payload["password"]
        }

        user_status_code, user_response_body = LoginUser.post_login_user(payload=payload)
        token = user_response_body["token"]["access_token"]
        announcement_status_code, announcement_response_body = CreateAnnouncement.post_create_announcement(token=token, data=announcement_data)
        announcement_id = announcement_response_body["id"]

        patch_status_code, patch_response_body = PatchAnnouncement.patch_announcement(
            token=token,
            data=announcement_patch_data,
            announcement_id=announcement_id
        )

        assert patch_status_code == 200
        for key, expected in announcement_data.items():
            actual = announcement_response_body.get(key)
            assert actual == expected

    @allure.title("Проверка редактирования объявления другого пользователя")
    def test_patch_announcement_for_other_user(self, user_payload):
        status_code, response_body = CreateUser.post_create_user(payload=user_payload)

        payload = {
            "email": response_body["user"]["email"],
            "password": user_payload["password"]
        }

        user_status_code, user_response_body = LoginUser.post_login_user(payload=payload)
        token = user_response_body["token"]["access_token"]
        announcement_status_code, announcement_response_body = CreateAnnouncement.post_create_announcement(token=token, data=announcement_data)
        announcement_id = announcement_response_body["id"]

        patch_status_code, patch_response_body = PatchAnnouncement.patch_announcement(
            token=token,
            data=announcement_patch_data,
            announcement_id=announcement_id
        )

        assert patch_status_code == 200
        for key, expected in announcement_data.items():
            actual = announcement_response_body.get(key)
            assert actual == expected