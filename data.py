# Пути для запросов API
BASE_URL = "https://stellarburgers.education-services.ru"
CREATE_USER_PATH = "/api/auth/register"
LOGIN_USER_PATH = "/api/auth/login"
EDIT_USER_PATH = "/api/auth/user"
ORDER_PATH = "/api/orders"
GET_INGREDIENTS_PATH = "/api/ingredients"
DELETE_USER_PATH = "/api/auth/user"

CREATE_USER_BODY_WITHOUT_EMAIL = {
    "password": "test123456",
    "name": "test"
}

CREATE_USER_BODY_WITHOUT_PASSWORD = {
    "email": "test@test.com",
    "name": "test"
}

CREATE_USER_BODY_WITHOUT_NAME = {
    "email": "test@test.com",
    "password": "test123456"
}

USER_ALREADY_EXISTS_RESPONSE = {
    "success": False,
    "message": "User already exists"
}

# Ответ если нет одного из обязательных полей

MISSING_REQUIRED_FIELD_RESPONSE = {
    "success": False,
    "message": "Email, password and name are required fields"
}

# Ответ если password или email некорректный при входе в систему

INVALID_PASSWORD_OR_EMAIL_RESPONSE = {
    "success": False,
    "message": "email or password are incorrect"
}

# Ответ если нет ингредиентов

NO_INGREDIENTS_RESPONSE = {
    "success": False,
    "message": "Ingredient ids must be provided"
}

# ID ингредиентов для заказа
# Булка
BUN_ID = "61c0c5a71d1f82001bdaaa6c"
# Соус
SAUCE_ID = "61c0c5a71d1f82001bdaaa75"
# Основной ингредиент
MAIN_ID = "61c0c5a71d1f82001bdaaa76"

# Невалидный ингредиент
INVALID_INGREDIENT_ID = "mayonez"

# Тело для заказа с валидными ингредиентами
VALID_ORDER_BODY = {
    "ingredients": [BUN_ID, SAUCE_ID, MAIN_ID]
}

# Тело для заказа с невалидным ингредиентом
INVALID_ORDER_BODY = {
    "ingredients": [BUN_ID, SAUCE_ID, INVALID_INGREDIENT_ID]
}

# Ответ если нет токена
NO_TOKEN_RESPONSE = {
    "success": False,
    "message": "You should be authorised"
}