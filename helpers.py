import random
import string
import requests

# Максимальная длина email, имени и пароля
MAX_LENGTH = 15

# Генерация email
def generate_email(length=MAX_LENGTH):
    return f"test{''.join(random.choices(string.ascii_lowercase + string.digits, k=length))}@test.com"

# Генерация имени
def generate_name(length=MAX_LENGTH):
    return f"test{''.join(random.choices(string.ascii_lowercase + string.digits, k=length))}"

# Генерация пароля
def generate_password(length=MAX_LENGTH):
    return f"test{''.join(random.choices(string.ascii_lowercase + string.digits, k=length))}"

def delete_user_request(base_url, delete_user_path, token):
    return requests.delete(
        f"{base_url}{delete_user_path}",
        headers={"Authorization": token}
    )

def build_user_body():
    return {
        "email": generate_email(),
        "password": generate_password(),
        "name": generate_name(),
    }

def create_user_request(base_url, create_user_path, user_body):
    # Отправляем запрос на создание пользователя.
    # Возвращаем response, чтобы тест или фикстура могли проверить результат.
    return requests.post(f"{base_url}{create_user_path}", json=user_body)