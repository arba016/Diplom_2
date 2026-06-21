import allure
import pytest
import requests

from data import BASE_URL, EDIT_USER_PATH, NO_TOKEN_RESPONSE
from helpers import generate_email, generate_name


def build_edit_user_body(edit_type, created_user):
    if edit_type == "email":
        return {
            "email": generate_email(),
            "name": created_user["name"],
        }
    if edit_type == "name":
        return {
            "email": created_user["email"],
            "name": generate_name(),
        }
    return {
        "email": generate_email(),
        "name": generate_name(),
    }


def build_unauthorized_edit_body(edit_type):
    if edit_type == "email":
        return {
            "email": generate_email(),
            "name": "test",
        }
    if edit_type == "name":
        return {
            "email": "test@test.com",
            "name": generate_name(),
        }
    return {
        "email": generate_email(),
        "name": generate_name(),
    }


@allure.suite("Изменение данных пользователя")
class TestEditUser:
    @allure.title("Изменить данные пользователя с авторизацией")
    @pytest.mark.parametrize("edit_type", ["email", "name", "email_and_name"])
    def test_edit_user_with_authorization(self, created_user, edit_type):
        with allure.step(f"Подготовить тело запроса для изменения поля '{edit_type}'"):
            edit_user_body = build_edit_user_body(edit_type, created_user)

        with allure.step("Отправить авторизованный запрос на изменение пользователя"):
            response_edit_user = requests.patch(
                f"{BASE_URL}{EDIT_USER_PATH}",
                json=edit_user_body,
                headers={"Authorization": created_user["token"]}
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_edit_user.status_code == 200
            assert response_edit_user.json()["success"] is True
            assert response_edit_user.json()["user"]["email"] == edit_user_body["email"]
            assert response_edit_user.json()["user"]["name"] == edit_user_body["name"]

    @allure.title("Изменить данные пользователя без авторизации")
    @pytest.mark.parametrize("edit_type", ["email", "name", "email_and_name"])
    def test_edit_user_without_authorization(self, edit_type):
        with allure.step(f"Подготовить тело запроса для неавторизованного изменения поля '{edit_type}'"):
            edit_user_body = build_unauthorized_edit_body(edit_type)

        with allure.step("Отправить запрос без авторизации"):
            response_edit_user = requests.patch(
                f"{BASE_URL}{EDIT_USER_PATH}",
                json=edit_user_body
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_edit_user.status_code == 401
            assert response_edit_user.json() == NO_TOKEN_RESPONSE