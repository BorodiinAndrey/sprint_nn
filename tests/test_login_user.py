import allure
from methods.create_user import CreateUser
from methods.login_user import LoginUser


@allure.feature("Тесты на логин пользователя")
class TestLoginUser:

    @allure.title("Проверка успешной авторизации ранее зарегистрированного пользователя")
    def test_login_user_success(self, user_payload):
        status_code, response_body = CreateUser.post_create_user(payload=user_payload)

        payload = {
            "email": response_body["user"]["email"],
            "password": user_payload["password"]
        }

        user_status_code, user_response_body = LoginUser.post_login_user(payload=payload)

        assert user_status_code == 201
        assert "access_token" in user_response_body["token"]
