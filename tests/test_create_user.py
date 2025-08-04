import allure
from methods.create_user import CreateUser


class TestCreateUser:

    @allure.title("Проверка успешной регистрации пользователя")
    def test_create_user_success(self, user_payload):
        status_code, response_body, token = CreateUser.post_create_user(payload=user_payload)
        assert status_code == 201
        assert "access_token" in response_body

    @allure.title("Проверка повторной регистрации пользователя")
    def test_create_user_with_the_same_data(self, user_payload):
        status_code, response_body, token = CreateUser.post_create_user(payload=user_payload)
        status_code, response_body, token = CreateUser.post_create_user(payload=user_payload)
        assert status_code == 400
        assert response_body["message"] == "Почта уже используется"
