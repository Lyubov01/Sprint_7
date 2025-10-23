import requests
import allure
from data.url import url, orders_list_endpoint

TIMEOUT = 10 


@allure.feature("Список заказов")
class TestGetOrdersList:

    @allure.title("Получение списка заказов — тело содержит список orders")
    def test_get_orders_list(self):
        with allure.step("Отправляем Get запрос на получение заказа"):
            response = requests.get(f"{url}{orders_list_endpoint}", timeout=TIMEOUT)
        
        with allure.step("Проверяем, что тело содержит список заказа"):
            body = response.json()
            assert "orders" in body and isinstance(body["orders"], list)