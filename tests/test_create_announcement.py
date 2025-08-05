import allure
from data.create_announcement_data import ANNOUNCEMENT_DATA
from methods.create_announcement import CreateAnnouncement
from methods.create_user import CreateUser


@allure.feature("Тесты на создание заказа")
class TestCreateAnnouncement:

    @allure.title("Проверка успешного создания объявления в любой категории")
    def test_create_announcement_success(self, user_payload):
        _, response_body = CreateUser.post_create_user(payload=user_payload)
        token = response_body["access_token"]["access_token"]
        announcement_status_code, announcement_response_body = CreateAnnouncement.post_create_announcement(token=token, data=ANNOUNCEMENT_DATA)

        assert announcement_status_code == 201
        for key, expected in ANNOUNCEMENT_DATA.items():
            actual = announcement_response_body.get(key)
            assert actual == expected
