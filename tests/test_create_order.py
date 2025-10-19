import requests
import allure
import pytest
from data.url import url, orders_list_endpoint

TIMEOUT = 10  

def make_order_body(colors=None):
    body = {
        "firstName": "Иван",
        "lastName": "Иванов",
        "address": "Ленина, 1",
        "metroStation": 4,
        "phone": "+7 123 456 78 98",
        "rentTime": 5,
        "deliveryDate": "2025-12-31",
        "comment": "Позвонить",
    }
    if colors is not None:
        body["color"] = colors
    return body


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа: BLACK/GREY/оба/без цвета — тело содержит track")
    @pytest.mark.parametrize(
        "colors",
        (
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            None, 
        ),
        ids=("BLACK", "GREY", "BOTH", "NO_COLOR"),
    )
    def test_create_order_param_colors(self, colors):
        payload = make_order_body(colors)
        response = requests.post(f"{url}{orders_list_endpoint}", json=payload, timeout=TIMEOUT)

        assert response.status_code in (200, 201), (
            f"Ожидали 200/201, получили {response.status_code}: {response.text}"
        )

        body = response.json()
        assert "track" in body, "В ответе нет поля 'track'"
        assert isinstance(body.get("track"), int), "track должен быть числом"
