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

        login = login_pass[0]
        password = login_pass[1]
        login_payload = {"login": login, "password": password}

        with allure.step("Отправляем POST запрос на создание логиан для курьера"):
            response = requests.post(f"{url}{login_courier_endpoint}", data=login_payload, timeout=TIMEOUT)
            assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}: {response.text}"
        with allure.step("Проверяем, что вернулся id"):    
            assert isinstance(response.json().get("id"), int), "Ожидали числовой id"

    @allure.title("Авторизация без пароля — код 400 и сообщение 'Недостаточно данных для входа'")
    def test_login_courier_missing_password(self):
        login_pass = register_new_courier_and_return_login_password()

        login = login_pass[0]
        payload = {
            "login": login,
            "password": ""}
        
        with allure.step("POST запрос на создание логина без пароля"):
            response = requests.post(f"{url}{login_courier_endpoint}", data=payload, timeout=TIMEOUT)
            assert response.status_code == 400, f"Ожидали 400, получили {response.status_code}: {response.text}"
        
        with allure.step("Проверяем текст ошибки"):
            assert response.json() == {
            "code": 400,"message": "Недостаточно данных для входа"}, "Неверный текст ошибки при авторизации без пароля"

    @allure.title("Для авторизации нужны обязательные поля — нет логин, код 400")
    def test_login_courier_missing_login(self):
        
        with allure.step("POST запрос без логина"):
            response = requests.post(f"{url}{login_courier_endpoint}", data={"password": "some_password_without_login"}, timeout=TIMEOUT)
        
        with allure.step("Проверяем текст и код ошибки"):    
            assert response.status_code == 400, f"Ожидали 400, получили {response.status_code}: {response.text}"
            assert response.json() == {
            "code": 400,"message": "Недостаточно данных для входа"}, "Неверный текст ошибки при отсутствии login"

    @allure.title("Неверный пароль для существующего логина, ошибка 404")
    def test_login_courier_wrong_password(self):
        login_pass = register_new_courier_and_return_login_password()

        login = login_pass[0]
        wrong_password = "incorrect_password_value"
        
        with allure.step("POST запрос на создание логина с неверным паролем"):    
            response = requests.post(
            f"{url}{login_courier_endpoint}",
            data={"login": login, "password": wrong_password},timeout=TIMEOUT)
        
        with allure.step("Проверяем, что вернулось корректное сообщение об ошибке и код 404"):    
            assert response.status_code == 404 or response.status_code == 400, (f"Ожидали 404/400, получили {response.status_code}: {response.text}")
            assert response.json().get("message") in {
            "Учетная запись не найдена",
            "Недостаточно данных для входа"}, "Неверный текст ошибки при неправильном пароле"

    @allure.title("Авторизация несуществующего пользователя, ошибка 404")
    def test_login_courier_nonexistent_user(self):
        
        with allure.step("POST запрос с несуществующим логином"):
            response = requests.post(
            f"{url}{login_courier_endpoint}",
            data={"login": "nonexistent_user_login_123", "password": "any_pass"}, timeout=TIMEOUT)
        
        with allure.step("Проверяем, что вернулось корректное сообщение об ошибке и код 404"): 
            assert response.status_code == 404 or response.status_code == 400, (f"Ожидали 404/400, получили {response.status_code}: {response.text}")
            assert response.json().get("message") in {"Учетная запись не найдена","Недостаточно данных для входа"}, "Неверный текст ошибки для несуществующего пользователя"
