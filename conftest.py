import pytest

from data import BASE_URL, CREATE_USER_PATH, DELETE_USER_PATH
from helpers import build_user_body, create_user_request, delete_user_request


@pytest.fixture
def user_cleanup():
    # Храним токены пользователей, которых нужно удалить после теста.
    tokens_to_delete = []

    def register_token(token):
        if token:
            tokens_to_delete.append(token)

    yield register_token

    for token in reversed(tokens_to_delete):
        response_delete_user = delete_user_request(
            BASE_URL,
            DELETE_USER_PATH,
            token
        )
        assert response_delete_user.status_code == 202
        assert response_delete_user.json()["success"] is True


@pytest.fixture
def created_user(user_cleanup):
    # Перед тестом создаём нового пользователя,
    # чтобы получить свежие данные и токен для авторизованных сценариев.
    user_body = build_user_body()

    response_create_user = create_user_request(
        BASE_URL,
        CREATE_USER_PATH,
        user_body
    )

    # Проверяем, что пользователь успешно создан.
    assert response_create_user.status_code == 200

    access_token = response_create_user.json()["accessToken"]
    user_cleanup(access_token)

    # Отдаём тесту и токен, и данные пользователя.
    return {
        "token": access_token,
        "email": user_body["email"],
        "password": user_body["password"],
        "name": user_body["name"],
    }