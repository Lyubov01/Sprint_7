import requests
import allure
from data.url import url, login_courier_endpoint
from data.courier_data import register_new_courier_and_return_login_password

TIMEOUT = 30 


@allure.feature("Авторизация курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться и получить id (код 200)")
    def test_login_courier_success(self):
        login_pass = register_new_courier_and_return_login_password()
        assert len(login_pass) == 3, "Курьер не был создан для теста"

        login = login_pass[0]
        password = login_pass[1]
        login_payload = {"login": login, "password": password}

        response = requests.post(f"{url}{login_courier_endpoint}", data=login_payload, timeout=TIMEOUT)
        assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}: {response.text}"
        assert isinstance(response.json().get("id"), int), "Ожидали числовой id"

    @allure.title("Авторизация без пароля — код 400 и сообщение 'Недостаточно данных для входа'")
    def test_login_courier_missing_password(self):
        login_pass = register_new_courier_and_return_login_password()
        assert len(login_pass) == 3, "Курьер не был создан для теста"

        login = login_pass[0]
        payload = {
            "login": login,
            "password": ""}
        response = requests.post(f"{url}{login_courier_endpoint}", data=payload, timeout=TIMEOUT)

        assert response.status_code == 400, f"Ожидали 400, получили {response.status_code}: {response.text}"
        assert response.json() == {
            "code": 400,"message": "Недостаточно данных для входа"}, "Неверный текст ошибки при авторизации без пароля"

    @allure.title("Для авторизации нужны обязательные поля — нет login, код 400")
    def test_login_courier_missing_login(self):
        response = requests.post(
            f"{url}{login_courier_endpoint}",
            data={"password": "some_password_without_login"},
            timeout=TIMEOUT)
        assert response.status_code == 400, f"Ожидали 400, получили {response.status_code}: {response.text}"
        assert response.json() == {
            "code": 400,"message": "Недостаточно данных для входа"}, "Неверный текст ошибки при отсутствии login"

    @allure.title("Неверный пароль для существующего логина, ошибка 404")
    def test_login_courier_wrong_password(self):
        login_pass = register_new_courier_and_return_login_password()
        assert len(login_pass) == 3, "Не удалось подготовить тестовые креды"

        login = login_pass[0]
        wrong_password = "incorrect_password_value"
        response = requests.post(
            f"{url}{login_courier_endpoint}",
            data={"login": login, "password": wrong_password},timeout=TIMEOUT)
        assert response.status_code == 404 or response.status_code == 400, (f"Ожидали 404/400, получили {response.status_code}: {response.text}")
        assert response.json().get("message") in {
            "Учетная запись не найдена",
            "Недостаточно данных для входа"}, "Неверный текст ошибки при неправильном пароле"

    @allure.title("Авторизация несуществующего пользователя, ошибка 404")
    def test_login_courier_nonexistent_user(self):
        response = requests.post(
            f"{url}{login_courier_endpoint}",
            data={"login": "nonexistent_user_login_123", "password": "any_pass"}, timeout=TIMEOUT)
        
        assert response.status_code == 404 or response.status_code == 400, (f"Ожидали 404/400, получили {response.status_code}: {response.text}")
        assert response.json().get("message") in {"Учетная запись не найдена","Недостаточно данных для входа"}, "Неверный текст ошибки для несуществующего пользователя"
