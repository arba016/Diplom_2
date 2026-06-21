import allure
import requests

from data import (
    BASE_URL,
    ORDER_PATH,
    VALID_ORDER_BODY,
    INVALID_ORDER_BODY,
    NO_INGREDIENTS_RESPONSE,
    NO_TOKEN_RESPONSE,
)


@allure.suite("Заказы")
class TestOrder:
    @allure.title("Создать заказ без авторизации")
    def test_create_order_without_authorization(self):
        with allure.step("Отправить запрос на создание заказа без авторизации"):
            response_order = requests.post(
                f"{BASE_URL}{ORDER_PATH}",
                json=VALID_ORDER_BODY
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_order.status_code == 200
            assert response_order.json()["name"] is not None
            assert response_order.json()["success"] is True
            assert response_order.json()["order"]["number"] is not None

    @allure.title("Создать заказ с авторизацией")
    def test_create_order_with_authorization(self, created_user):
        with allure.step("Отправить запрос на создание заказа с авторизацией"):
            response_order = requests.post(
                f"{BASE_URL}{ORDER_PATH}",
                json=VALID_ORDER_BODY,
                headers={"Authorization": created_user["token"]}
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_order.status_code == 200
            assert response_order.json()["name"] is not None
            assert response_order.json()["success"] is True
            assert response_order.json()["order"]["number"] is not None

    @allure.title("Создать заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self):
        with allure.step("Отправить запрос с неверным хешем ингредиента"):
            response_order = requests.post(
                f"{BASE_URL}{ORDER_PATH}",
                json=INVALID_ORDER_BODY
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_order.status_code == 500
            assert "Internal Server Error" in response_order.text

    @allure.title("Создать заказ без ингредиентов")
    def test_create_order_without_ingredients(self):
        with allure.step("Отправить запрос без ингредиентов"):
            response_order = requests.post(
                f"{BASE_URL}{ORDER_PATH}",
                json={}
            )

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_order.status_code == 400
            assert response_order.json() == NO_INGREDIENTS_RESPONSE

    @allure.title("Получить заказы неавторизованного пользователя")
    def test_get_orders_without_token(self):
        with allure.step("Отправить запрос без авторизации"):
            response_get_orders = requests.get(f"{BASE_URL}{ORDER_PATH}")

        with allure.step("Проверить код ответа и тело ответа"):
            assert response_get_orders.status_code == 401
            assert response_get_orders.json() == NO_TOKEN_RESPONSE

    @allure.title("Получить заказы авторизованного пользователя")
    def test_get_orders_with_token(self, created_user):
        with allure.step("Создать заказ для авторизованного пользователя"):
            response_create_order = requests.post(
                f"{BASE_URL}{ORDER_PATH}",
                json=VALID_ORDER_BODY,
                headers={"Authorization": created_user["token"]}
            )
            assert response_create_order.status_code == 200

        with allure.step("Запросить список заказов пользователя"):
            response_get_orders = requests.get(
                f"{BASE_URL}{ORDER_PATH}",
                headers={"Authorization": created_user["token"]}
            )

        with allure.step("Проверить код ответа и наличие нового заказа в списке"):
            created_order_number = response_create_order.json()["order"]["number"]
            response_orders = response_get_orders.json()["orders"]

            assert response_get_orders.status_code == 200
            assert response_get_orders.json()["success"] is True
            assert response_orders is not None
            assert any(
                order["number"] == created_order_number for order in response_orders
            )