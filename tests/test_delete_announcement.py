import allure

from data.create_announcement_data import announcement_data
from data.delete_announcement_data import DELETE_MESSAGE
from methods.create_announcement import CreateAnnouncement
from methods.create_user import CreateUser
from methods.delete_announcement import DeleteAnnouncement
from methods.login_user import LoginUser


@allure.feature("Тесты на удаление объявление")
class TestDeleteAnnouncement:

    @allure.title("Проверка успешного удаления объявления")
    def test_delete_announcement_success(self, user_payload):
        status_code, response_body = CreateUser.post_create_user(payload=user_payload)

        payload = {
            "email": response_body["user"]["email"],
            "password": user_payload["password"]
        }

        user_status_code, user_response_body = LoginUser.post_login_user(payload=payload)
        token = user_response_body["token"]["access_token"]
        announcement_status_code, announcement_response_body = CreateAnnouncement.post_create_announcement(token=token, data=announcement_data)
        announcement_id = announcement_response_body["id"]

        delete_status_code, delete_response_body = DeleteAnnouncement.delete_announcement(token=token, announcement_id=announcement_id)
        assert delete_status_code == 200
        assert delete_response_body["message"] == DELETE_MESSAGE
