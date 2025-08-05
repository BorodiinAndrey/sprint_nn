import allure
from data.create_announcement_data import ANNOUNCEMENT_DATA
from data.delete_announcement_data import DELETE_MESSAGE
from methods.create_announcement import CreateAnnouncement
from methods.create_user import CreateUser
from methods.delete_announcement import DeleteAnnouncement


@allure.feature("Тесты на удаление объявление")
class TestDeleteAnnouncement:

    @allure.title("Проверка успешного удаления объявления")
    def test_delete_announcement_success(self, user_payload):
        _, response_body = CreateUser.post_create_user(payload=user_payload)
        token = response_body["access_token"]["access_token"]

        _, announcement_response_body = CreateAnnouncement.post_create_announcement(token=token, data=ANNOUNCEMENT_DATA)
        announcement_id = announcement_response_body["id"]

        delete_status_code, delete_response_body = DeleteAnnouncement.delete_announcement(token=token, announcement_id=announcement_id)
        assert delete_status_code == 200
        assert delete_response_body["message"] == DELETE_MESSAGE
