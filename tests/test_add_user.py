import allure
import pytest
import requests

from data import (
    BASE_URL,
    CREATE_USER_PATH,
    CREATE_USER_BODY_WITHOUT_EMAIL,
    CREATE_USER_BODY_WITHOUT_PASSWORD,
    CREATE_USER_BODY_WITHOUT_NAME,
    USER_ALREADY_EXISTS_RESPONSE,
    MISSING_REQUIRED_FIELD_RESPONSE,
)
from helpers import build_user_body


@allure.suite("Создание пользователя")
class TestCreateUser:
    @allure.title("Создать уникального пользователя")
    def test_create_unique_user(self, user_cleanup):
        with allure.step("Подготовить уникальные данные пользователя"):
            create_user_body = build_user_body()

        with allure.step("Отправить запрос на создание нового пользователя"):
            response = requests.post(
                f"{BASE_URL}{CREATE_USER_PATH}",
                json=create_user_body
            )

        with allure.step("Добавить созданного пользователя в очистку после теста"):
            assert response.status_code == 200
            user_cleanup(response.json()["accessToken"])

        with allure.step("Проверить код ответа и тело ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == create_user_body["email"]
            assert response.json()["user"]["name"] == create_user_body["name"]
            assert response.json()["accessToken"] is not None
            assert response.json()["refreshToken"] is not None

    @allure.title("Создать уже зарегистрированного пользователя")
    def test_create_existing_user(self, user_cleanup):
        with allure.step("Подготовить уникальные данные пользователя"):
            create_user_body = build_user_body()

        with allure.step("Создать пользователя в первый раз"):
            first_response = requests.post(
                f"{BASE_URL}{CREATE_USER_PATH}",
                json=create_user_body
            )

        with allure.step("Добавить созданного пользователя в очистку после теста"):
            assert first_response.status_code == 200
            user_cleanup(first_response.json()["accessToken"])

        with allure.step("Повторно отправить тот же запрос на регистрацию"):
            second_response = requests.post(
                f"{BASE_URL}{CREATE_USER_PATH}",
                json=create_user_body
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert first_response.status_code == 200
            assert second_response.status_code == 403
            assert second_response.json() == USER_ALREADY_EXISTS_RESPONSE

    @allure.title("Создать пользователя без обязательного поля")
    @pytest.mark.parametrize(
        "create_user_body",
        [
            CREATE_USER_BODY_WITHOUT_EMAIL,
            CREATE_USER_BODY_WITHOUT_PASSWORD,
            CREATE_USER_BODY_WITHOUT_NAME,
        ],
    )
    def test_create_user_without_required_field(self, create_user_body):
        with allure.step("Отправить запрос без одного из обязательных полей"):
            response = requests.post(
                f"{BASE_URL}{CREATE_USER_PATH}",
                json=create_user_body
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response.status_code == 403
            assert response.json() == MISSING_REQUIRED_FIELD_RESPONSE