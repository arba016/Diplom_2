import allure
import requests

from data import BASE_URL, LOGIN_USER_PATH, INVALID_PASSWORD_OR_EMAIL_RESPONSE
from helpers import generate_email, generate_password


@allure.suite("Логин пользователя")
class TestLoginUser:
    @allure.title("Логин под существующим пользователем")
    def test_login_with_existing_user(self, created_user):
        with allure.step("Подготовить данные для входа существующего пользователя"):
            login_body = {
                "email": created_user["email"],
                "password": created_user["password"],
            }

        with allure.step("Отправить запрос на логин"):
            response_login_user = requests.post(
                f"{BASE_URL}{LOGIN_USER_PATH}",
                json=login_body
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_login_user.status_code == 200
            assert response_login_user.json()["success"] is True
            assert response_login_user.json()["accessToken"] is not None
            assert response_login_user.json()["refreshToken"] is not None
            assert response_login_user.json()["user"]["email"] == created_user["email"]
            assert response_login_user.json()["user"]["name"] == created_user["name"]

    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_wrong_email_and_password(self, created_user):
        with allure.step("Подготовить неверные учетные данные"):
            login_body = {
                "email": generate_email(),
                "password": generate_password(),
            }

        with allure.step("Отправить запрос на логин с неверными данными"):
            response_login_user = requests.post(
                f"{BASE_URL}{LOGIN_USER_PATH}",
                json=login_body
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_login_user.status_code == 401
            assert response_login_user.json() == INVALID_PASSWORD_OR_EMAIL_RESPONSE