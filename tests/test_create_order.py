import requests
import allure
import pytest
from data.url import url, orders_list_endpoint
from helpers.orders import make_order_body

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа: BLACK/GREY/оба/без цвета — ответ содержит track")
    @pytest.mark.parametrize(
        "colors",
        (["BLACK"], ["GREY"], ["BLACK", "GREY"], None),
        ids=("BLACK", "GREY", "BOTH", "NO_COLOR"),
    )
    def test_create_order_param_colors(self, http_timeout, colors):
        with allure.step("Формируем тело заказа"):
            payload = make_order_body(colors)

        with allure.step("POST /api/v1/orders"):
            resp = requests.post(f"{url}{orders_list_endpoint}", json=payload, timeout=http_timeout)

        with allure.step("Проверяем статус 200/201 и наличие track"):
            assert resp.status_code in (200, 201), f"Ожидали 200/201, получили {resp.status_code}: {resp.text}"
            body = resp.json()
            assert "track" in body, "В ответе нет поля 'track'"
            assert isinstance(body.get("track"), int), "track должен быть числом"
