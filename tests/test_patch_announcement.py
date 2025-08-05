import allure
from data.create_announcement_data import ANNOUNCEMENT_DATA
from data.patch_announcement_data import ANNOUNCEMENT_PATCH_DATA, PATCH_OTHER_USER_ANNOUNCEMENT_MESSAGE
from helper.helper_user import create_user_password, create_user_email
from methods.create_announcement import CreateAnnouncement
from methods.create_user import CreateUser
from methods.login_user import LoginUser
from methods.patch_announcement import PatchAnnouncement


@allure.feature("Тесты на редактирование объявления")
class TestPatchAnnouncement:

    @allure.title("Проверка успешного редактирования любого поля объявления")
    def test_patch_announcement(self, user_payload):
        _, response_body = CreateUser.post_create_user(payload=user_payload)

        payload = {
            "email": response_body["user"]["email"],
            "password": user_payload["password"]
        }

        _, user_response_body = LoginUser.post_login_user(payload=payload)
        token = user_response_body["token"]["access_token"]
        _, announcement_response_body = CreateAnnouncement.post_create_announcement(token=token, data=ANNOUNCEMENT_DATA)
        announcement_id = announcement_response_body["id"]

        patch_status_code, patch_response_body = PatchAnnouncement.patch_announcement(
            token=token,
            data=ANNOUNCEMENT_PATCH_DATA,
            announcement_id=announcement_id
        )

        assert patch_status_code == 200
        for key, expected in ANNOUNCEMENT_PATCH_DATA.items():
            actual = patch_response_body.get(key)
            assert actual == expected

    @allure.title("Проверка редактирования объявления другого пользователя")
    def test_patch_announcement_for_other_user(self, user_payload):

        _, response_body_user_1 = CreateUser.post_create_user(payload=user_payload)

        password = create_user_password()
        new_user_payload = {
            "email": create_user_email(),
            "password": password,
            "submitPassword": password
        }

        _, response_body_user_2 = CreateUser.post_create_user(payload=new_user_payload)

        token_user_1 = response_body_user_1["access_token"]["access_token"]
        token_user_2 = response_body_user_2["access_token"]["access_token"]

        _, announcement_response_body = CreateAnnouncement.post_create_announcement(token=token_user_1, data=ANNOUNCEMENT_DATA)
        announcement_id = announcement_response_body["id"]

        patch_status_code, patch_response_body = PatchAnnouncement.patch_announcement(
            token=token_user_2,
            data=ANNOUNCEMENT_PATCH_DATA,
            announcement_id=announcement_id
        )

        assert patch_status_code == 401
        assert patch_response_body["message"] == PATCH_OTHER_USER_ANNOUNCEMENT_MESSAGE
