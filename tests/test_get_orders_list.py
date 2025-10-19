import requests
import allure
from data.url import url, orders_list_endpoint

TIMEOUT = 10 


@allure.feature("Список заказов")
class TestGetOrdersList:

    @allure.title("Получение списка заказов — тело содержит список orders")
    def test_get_orders_list(self):
        response = requests.get(f"{url}{orders_list_endpoint}", timeout=TIMEOUT)

        assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}: {response.text}"

        body = response.json()

        assert "orders" in body, "В ответе отсутствует ключ 'orders'"
        assert isinstance(body["orders"], list), "Поле 'orders' должно быть списком"