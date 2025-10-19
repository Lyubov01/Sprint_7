import requests
import allure
from data.url import url, create_courier_endpoint, login_courier_endpoint
from data.courier_data import generation_new_data_courier, register_new_courier_and_return_login_password

TIMEOUT = 10 


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Создание курьера — код 201 и тело 'OK' или 'TRUE' ")
    def test_create_courier_success(self):
        payload = generation_new_data_courier()

        response = requests.post(f"{url}{create_courier_endpoint}", data=payload, timeout=TIMEOUT)
        assert response.status_code == 201, f"Ожидали 201, получили {response.status_code}: {response.text}"
        assert response.json() == {"ok": True}, "Ответ не содержит 'OK' или 'TRUE'"

        login_payload = {"login": payload["login"], "password": payload["password"]}
        login_resp = requests.post(f"{url}{login_courier_endpoint}", data=login_payload, timeout=TIMEOUT)
        assert login_resp.status_code == 200, f"Login: ожидали 200, получили {login_resp.status_code}"
        courier_id = login_resp.json().get("id")
        assert isinstance(courier_id, int), "Ожидали числовой id"

        delete_resp = requests.delete(f"{url}{create_courier_endpoint}/{courier_id}", timeout=TIMEOUT)
        assert delete_resp.status_code == 200, f"Delete: ожидали 200, получили {delete_resp.status_code}"

    @allure.title("Создание курьера с дублирующими кредами — код 409")
    def test_create_courier_duplicate(self):
        login_pass = register_new_courier_and_return_login_password()
        assert len(login_pass) == 3, "Не удалось создать первоначального курьера"

        login = login_pass[0]
        password = login_pass[1]
        first_name = login_pass[2]
        payload = {"login": login, "password": password, "firstName": first_name}

        response = requests.post(f"{url}{create_courier_endpoint}", data=payload, timeout=TIMEOUT)
        assert response.status_code == 409, f"Ожидали 409, получили {response.status_code}: {response.text}"
        assert response.json() == {
            "code": 409,
            "message": "Этот логин уже используется. Попробуйте другой."
        }, "Неверный текст ошибки при дублировании логина"

    @allure.title("Создание курьера без обязательных полей — код 400")
    def test_create_courier_without_password(self):
        data = generation_new_data_courier()
        payload = {"login": data["login"], "firstName": data["firstName"]}

        response = requests.post(f"{url}{create_courier_endpoint}", data=payload, timeout=TIMEOUT)
        assert response.status_code == 400, f"Ожидали 400, получили {response.status_code}: {response.text}"
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для создания учетной записи"
        }, "Неверный текст ошибки при отсутствии поля password"
